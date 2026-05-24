import streamlit as st

def encrypt_data(file_content):
    secured_list = []
    # This turns the uploaded file bytes into readable lines
    lines = file_content.decode("utf-8").splitlines()

    for line in lines:
        parts = line.strip().split(",")
        if len(parts) == 2:
            name = parts[0].strip()
            balance = float(parts[1])

            # Masking logic: Show half the name
            visible = 1 if len(name) <= 1 else len(name) // 2

            if balance >= 1000:
                masked = f"[Grade A] Secure: {name[0:visible]}..."
            elif balance >= 100:
                masked = f"[Grade B] Secure: {name[0:visible]}***"
            else:
                masked = f"[Grade C] Secure: {name[0:visible]}###"
            secured_list.append(masked)
    return secured_list


# User Interface
st.set_page_config(page_title="Financial Vault", page_icon="🔒")
st.title("🔒 Financial Vault: PII Masking Tool")
st.markdown("""
    **Protect your privacy.** 
    This tool automatically identifies and masks sensitive Personal Identifiable Information (PII) 
    from financial statements, allowing you to share data safely with advisors or apps.
""")
st.write("Upload a `.txt` file with names and balances to see the secure masking in action.")

with st.sidebar:
    st.header("📋 Audit Classification Key")
    st.write("This application redacts PII and appends an audit tag based on balance milestones:")

    st.success(
        "**[Grade A] Enterprise Account Tag**\n\nBalances ≥ $1,000. Uses a trailing `...` locator string for high-balance tracking.")
    st.info(
        "**[Grade B] Mid-Tier Account Tag**\n\nBalances between $100 and $999. Uses a trailing `***` locator string.")
    st.warning("**[Grade C] Retail Account Tag**\n\nBalances under $100. Uses a trailing `###` locator string.")

    st.divider()
    st.caption("Data processed uniformly via character-truncation formatting.")

# User guide:
with st.expander("See expected file format"):
    st.code("""
    Rodolfo Cardenas, 5000.00
    John Doe, 150.00
    Jane Smith, 50.00
    """, language="text")

# Starting Upload box
uploaded_file = st.file_uploader("Choose your data file", type="txt")

if uploaded_file is not None:
    # Run the logic when a file is uploaded
    results = encrypt_data(uploaded_file.read())

    # Create two columns side-by-side (ratio of 3 to 1)
    col1, col2 = st.columns([3, 1])

    # LEFT COLUMN Preview section
    with col1:
        st.subheader("Processed Results")
        for item in results:
            st.success(item)

    # RIGHT COLUMN Action section (Anchored at the top)
    with col2:
        st.subheader("Actions")

        downloadable_text = "\n".join(results)

        st.download_button(
            label = "📥 Download (.txt)",
            data = downloadable_text,
            file_name = "secured_financial_data.txt",
            mime = "text/plain",
            use_container_width = True
        )