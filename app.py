import streamlit as st
from pii_sanitizer import PIISanitizer

REGEX_MODE = "Regex only"
AI_MODE = "Regex + AI (local model)"
AI_ONLY_MODE = "AI only (local model)"

# User Interface
st.set_page_config(page_title="Financial Vault", page_icon="🔒")
sanitizer = PIISanitizer()
st.title("🔒 Financial Vault: PII Masking Tool")
st.markdown("""
    **Protect your privacy.**
    This tool automatically identifies and masks sensitive Personal Identifiable Information (PII)
    from financial statements, allowing you to share data safely with advisors or apps.
""")
st.write("Upload a `.txt` file containing text with phone numbers, emails, SSNs, names or addresses.")

with st.sidebar:
    st.header("📋 Detection Key")
    st.info("**📞 Phone Numbers**\n\nFormat: `XXX-XXX-XXXX` → `[MASKED_PHONE]`")
    st.success("**📧 Email Addresses**\n\nAny valid email format → `[MASKED_EMAIL]`")
    st.warning("**🔒 Social Security Numbers**\n\nFormat: `XXX-XX-XXXX` → `[MASKED_SSN]`")
    st.error("**🤖 Names and Addresses (AI modes)**\n\nFound by a local LLM → `[MASKED_NAME]`, `[MASKED_ADDRESS]`")

    st.divider()
    st.header("⚙️ Detection mode")
    mode = st.radio("Choose a mode", [REGEX_MODE, AI_MODE, AI_ONLY_MODE])
    st.caption("AI modes run a local model through Ollama on your own computer. "
               "In 'Regex + AI', the model only sees text already masked by regex. "
               "In 'AI only', it sees the raw text, including any phone numbers and SSNs.")

with st.expander("See expected file format"):
    st.code("""
    Contact Jane Smith at 555-123-4567 or jane@example.com.
    Her SSN on file is 123-45-6789 and she lives at 9 Elm Road, Austin.
    """, language="text")

uploaded_file = st.file_uploader("Choose your data file", type="txt")

if uploaded_file is not None:
    original = uploaded_file.read().decode("utf-8")

    # Regex handles the fixed formats (also the baseline for comparison)
    regex_result = sanitizer.mask_text(original)
    final_result = regex_result
    kept, rejected = [], []

    # Optional AI pass
    if mode in (AI_MODE, AI_ONLY_MODE):
        try:
            from llm_pii_detector import find_pii_with_llm, mask_items, ALL_TYPES
            with st.spinner("Asking the local model..."):
                if mode == AI_MODE:
                    kept, rejected = find_pii_with_llm(regex_result)
                    final_result = mask_items(regex_result, kept)
                else:
                    kept, rejected = find_pii_with_llm(
                        original, allowed_types=ALL_TYPES, skip_fixed_formats=False)
                    final_result = mask_items(original, kept)
        except Exception as error:
            st.warning(f"AI pass unavailable ({error}). Showing the regex-only result.")

    st.subheader("Processed Results")
    if mode != REGEX_MODE:
        left, right = st.columns(2)
        with left:
            st.markdown("**Regex only**")
            st.success(regex_result)
        with right:
            st.markdown(f"**{mode}**")
            st.success(final_result)
        st.caption(f"AI found {len(kept)} item(s): {[i['text'] for i in kept]}")
        if rejected:
            st.caption(f"{len(rejected)} AI suggestion(s) were discarded because "
                       "they were not in the document or were malformed.")
    else:
        st.success(final_result)

    st.download_button(
        label="📥 Download (.txt)",
        data=final_result,
        file_name="secured_financial_data.txt",
        mime="text/plain",
    )