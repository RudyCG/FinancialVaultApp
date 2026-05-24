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

    # Show the results on the screen
    st.subheader("Processed Results")
    for item in results:
        st.success(item)  # results look better and green color

    #Download button
    st.divider()
    download_file = "\n".join(results)
    st.download_button(
        label="Download Masked Data (.txt)",
        data = download_file,
        file_name = "secured_data.txt",
        mime = "text/plain"
    )