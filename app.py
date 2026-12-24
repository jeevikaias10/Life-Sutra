
import streamlit as st

st.set_page_config(
    page_title="Life Sutra",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #FAF8FF;
}
h1 {
    color: #6C3CCB;
}
.stButton button {
    background-color: #7545C8;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("📚 Life Sutra")
st.subheader("Research Paper Submission Portal")

st.write(
    "Welcome to Life Sutra. "
    "Submit your research paper using our academic submission portal."
)

st.divider()

st.header("1. Research Details")

paper_title = st.text_input("Research Paper Title")

category = st.text_input(
    "Research Category / Subject Area"
)

abstract = st.text_area("Abstract")

keywords = st.text_input(
    "Keywords (3–8)"
)

research_type = st.selectbox(
    "Research Type",
    [
        "Select Research Type",
        "Original Research",
        "Review Paper",
        "Case Study",
        "Conceptual Paper",
        "Other"
    ]
)

methodology = st.text_area(
    "Research Methodology"
)

iks_domain = st.text_input(
    "Relevant Indian Knowledge System (IKS) Domain"
)

st.divider()

st.header("2. Author Information")

full_name = st.text_input("Full Name")
email = st.text_input("Email Address")
institution = st.text_input("Institution / Organization")
department = st.text_input("Department")
country = st.text_input("Country")
orcid = st.text_input("ORCID ID (Optional)")

st.subheader("Co-author Details")
coauthors = st.text_area(
    "Enter Co-author Details"
)

st.divider()

st.header("3. Manuscript Upload")

paper = st.file_uploader(
    "Upload Research Paper (PDF/DOCX)",
    type=["pdf", "docx"]
)

supplementary = st.file_uploader(
    "Figures / Tables / Supplementary Files",
    accept_multiple_files=True
)

references = st.text_area(
    "References and Bibliography"
)

st.divider()

if st.button("Submit Research Paper"):
    if not paper_title or not full_name or not email:
        st.error("Please complete the required fields.")
    elif paper is None:
        st.error("Please upload your research paper.")
    else:
        st.success("Form details validated successfully!")
        st.info("Database submission will be implemented in the next stage.")
