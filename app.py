import streamlit as st
from pii_sanitizer import PIISanitizer

# User Interface
st.set_page_config(page_title="Financial Vault", page_icon="🔒")
sanitizer = PIISanitizer() #Initializing instance
st.title("🔒 Financial Vault: PII Masking Tool")
st.markdown("""
    **Protect your privacy.** 
    This tool automatically identifies and masks sensitive Personal Identifiable Information (PII) 
    from financial statements, allowing you to share data safely with advisors or apps.
""")
st.write("Upload a `.txt` file containing any text with phone numbers, emails, or SSNs to see the masking in action.")

with st.sidebar:
    st.header("📋 Detection Key")
    st.write("This application scans your text and masks the following types of sensitive data:")

    st.info("**📞 Phone Numbers**\n\nFormat: `XXX-XXX-XXXX` → masked as `[MASKED_PHONE]`")
    st.success("**📧 Email Addresses**\n\nAny valid email format → masked as `[MASKED_EMAIL]`")
    st.warning("**🔒 Social Security Numbers**\n\nFormat: `XXX-XX-XXXX` → masked as `[MASKED_SSN]`")

    st.divider()
    st.caption("Detection powered by pattern matching (regex) across the full text.")

# User guide:
with st.expander("See expected file format"):
    st.code("""
    Contact John Doe at 619-233-2323 or john@example.com.
    His SSN on file is 123-45-6789.
    """, language="text")

# Starting Upload box
uploaded_file = st.file_uploader("Choose your data file", type="txt")

if uploaded_file is not None:
    # Run the logic when a file is uploaded
    results = sanitizer.mask_text(uploaded_file.read().decode("utf-8"))

    # Create two columns side-by-side (ratio of 3 to 1)
    col1, col2 = st.columns([3, 1])

    # LEFT COLUMN Preview section
    with col1:
        st.subheader("Processed Results")
        st.success(results)

    # RIGHT COLUMN Action section (Anchored at the top)
    with col2:
        st.subheader("Actions")

        downloadable_text = results

        st.download_button(
            label = "📥 Download (.txt)",
            data = downloadable_text,
            file_name = "secured_financial_data.txt",
            mime = "text/plain",
            use_container_width = True
        )
