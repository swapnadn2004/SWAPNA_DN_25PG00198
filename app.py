import streamlit as st
import os

from src.report_generator import generate_report
from src.pdf_generator import create_pdf
from src.guardrails import check_guardrails
from src.document_manager import add_document, delete_document

# ---------------------------
# CONFIG
# ---------------------------
st.set_page_config(
    page_title="Enterprise Financial RAG",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Enterprise Financial RAG System")
st.subheader("AI-Powered Financial Research Report Generator using RAG")

st.markdown("---")

# ---------------------------
# STATE INIT
# ---------------------------
if "report" not in st.session_state:
    st.session_state.report = None

if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = None

# ---------------------------
# CREATE FOLDER SAFETY
# ---------------------------
os.makedirs("data/annual_reports", exist_ok=True)

# ---------------------------
# SIDEBAR
# ---------------------------
st.sidebar.header("📂 Document Management (CRUD)")

uploaded_file = st.sidebar.file_uploader("Upload PDF Document")
doc_id = st.sidebar.text_input("Enter Document ID")

# ---------------------------
# ADD DOCUMENT
# ---------------------------
if st.sidebar.button("➕ Add Document"):

    if uploaded_file and doc_id:

        try:
            save_path = os.path.join("data/annual_reports", uploaded_file.name)

            with open(save_path, "wb") as f:
                f.write(uploaded_file.read())

            add_document(save_path, doc_id)

            st.sidebar.success("Document Added Successfully!")

            st.session_state.report = None
            st.session_state.pdf_path = None

        except Exception as e:
            st.sidebar.error(f"Error adding document: {str(e)}")

    else:
        st.sidebar.warning("Please upload file and enter document ID")

# ---------------------------
# DELETE DOCUMENT
# ---------------------------
delete_id = st.sidebar.text_input("Delete Document ID")

if st.sidebar.button("🗑️ Delete Document"):

    if delete_id:

        try:
            delete_document(delete_id)

            st.sidebar.success("Document Deleted Successfully!")

            st.session_state.report = None
            st.session_state.pdf_path = None

        except Exception as e:
            st.sidebar.error(f"Error deleting document: {str(e)}")

    else:
        st.sidebar.warning("Please enter document ID to delete")

# ---------------------------
# MAIN QUERY
# ---------------------------
query = st.text_input(
    "Enter Research Topic",
    placeholder="Example: AI investments by Indian IT companies"
)

# ---------------------------
# GENERATE REPORT
# ---------------------------
if st.button("🚀 Generate Report"):

    if not query.strip():
        st.warning("Please enter a research topic.")

    else:
        try:
            is_safe, message = check_guardrails(query)

            if not is_safe:
                st.error(f"🚫 Blocked: {message}")
                st.session_state.report = None
                st.session_state.pdf_path = None

            else:
                with st.spinner("Generating intelligent financial report..."):

                    report = generate_report(query)

                    if not report:
                        st.error("No report generated")
                    else:
                        st.session_state.report = report
                        st.session_state.pdf_path = create_pdf(report)

        except Exception as e:
            st.error(f"System Error: {str(e)}")

# ---------------------------
# OUTPUT
# ---------------------------
if st.session_state.report:

    st.success("✅ Report Generated Successfully")

    st.markdown("## 📄 Generated Report")
    st.markdown(st.session_state.report)

    if st.session_state.pdf_path and os.path.exists(st.session_state.pdf_path):

        with open(st.session_state.pdf_path, "rb") as pdf_file:
            st.download_button(
                label="📥 Download PDF Report",
                data=pdf_file,
                file_name="financial_report.pdf",
                mime="application/pdf"
            )

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("---")
st.caption("Enterprise Financial RAG | FAISS + Gemini + FlashRank + Streamlit")