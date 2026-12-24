
import streamlit as st
import re

st.set_page_config(
    page_title="Life Sutra | Research Submission",
    page_icon="📚",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #FAF8F5;
    color: #302B35;
}
.main-header {
    background: linear-gradient(120deg, #302044, #69468C);
    padding: 28px;
    border-radius: 16px;
    text-align: center;
    color: white;
    margin-bottom: 22px;
}
.main-header h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 5px;
}
.main-header p {
    color: #E9DDF2;
    font-size: 16px;
}
.section-title {
    background: #E9DDF2;
    color: #302044;
    padding: 13px 18px;
    border-left: 5px solid #69468C;
    border-radius: 8px;
    font-size: 21px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 15px;
}
.stButton button {
    background: linear-gradient(135deg, #176B68, #238C83);
    color: white;
    border: 2px solid #C6A36A;
    border-radius: 9px;
    font-weight: bold;
    min-height: 42px;
}
.stButton button:hover {
    background: #10514F;
    color: white;
    border: 2px solid #C6A36A;
}
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background: white;
    border-radius: 7px;
}
div[data-testid="stFileUploader"] {
    background: #F3E5E8;
    padding: 12px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="main-header">
    <h1>📚 LIFE SUTRA</h1>
    <p>Research Paper Submission Portal</p>
    <p>Share Knowledge • Inspire Research • Create Impact</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
Welcome to **Life Sutra**. Submit your research paper using the form below.
""")

# ---------- SESSION STATE ----------
if "coauthors" not in st.session_state:
    st.session_state.coauthors = 1

# ---------- 1. RESEARCH DETAILS ----------
st.markdown('<div class="section-title">1. Research Details</div>',
            unsafe_allow_html=True)

research_title = st.text_input("Research Paper Title *",
                               key="research_title")

research_category = st.text_input("Research Category / Subject Area *",
                                  key="research_category")

abstract = st.text_area("Abstract *", height=150,
                        key="abstract")

keywords = st.text_input(
    "Keywords (3–8, separated by commas) *",
    key="keywords"
)

research_type = st.selectbox(
    "Research Type *",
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
    "Research Methodology *",
    height=100,
    key="methodology"
)

iks_domain = st.text_input(
    "Relevant Indian Knowledge System (IKS) Domain *",
    key="iks_domain"
)

# ---------- 2. AUTHOR INFORMATION ----------
st.markdown('<div class="section-title">2. Author Information</div>',
            unsafe_allow_html=True)

st.markdown("### Main Author Details")

author_name = st.text_input("Full Name *", key="author_name")
author_email = st.text_input("Email Address *", key="author_email")
author_institution = st.text_input(
    "Institution / Organization *", key="author_institution"
)
author_department = st.text_input("Department *", key="author_department")
author_country = st.text_input("Country *", value="India",
                               key="author_country")
author_orcid = st.text_input("ORCID ID (Optional)", key="author_orcid")

st.markdown("---")
st.markdown("### Co-author Details")

st.caption("Add multiple co-authors. Each co-author has the same details as the main author.")

# Add co-author button
if st.button("＋ Add Co-author", key="add_coauthor"):
    st.session_state.coauthors += 1

coauthor_data = []

for i in range(st.session_state.coauthors):
    with st.container(border=True):
        st.markdown(f"**Co-author {i + 1}**")

        c_name = st.text_input(
            "Full Name *",
            key=f"co_name_{i}"
        )
        c_email = st.text_input(
            "Email Address *",
            key=f"co_email_{i}"
        )
        c_institution = st.text_input(
            "Institution / Organization *",
            key=f"co_institution_{i}"
        )
        c_department = st.text_input(
            "Department *",
            key=f"co_department_{i}"
        )
        c_country = st.text_input(
            "Country *",
            value="India",
            key=f"co_country_{i}"
        )
        c_orcid = st.text_input(
            "ORCID ID (Optional)",
            key=f"co_orcid_{i}"
        )

        coauthor_data.append({
            "name": c_name,
            "email": c_email,
            "institution": c_institution,
            "department": c_department,
            "country": c_country,
            "orcid": c_orcid
        })

        if st.button("🗑 Delete Co-author", key=f"delete_co_{i}"):
            if st.session_state.coauthors > 0:
                st.session_state.coauthors -= 1
            st.rerun()

# ---------- 3. MANUSCRIPT UPLOAD ----------
st.markdown('<div class="section-title">3. Manuscript Upload</div>',
            unsafe_allow_html=True)

research_paper = st.file_uploader(
    "Research Paper Upload (PDF/DOCX) *",
    type=["pdf", "docx"],
    key="research_paper"
)

supplementary_files = st.file_uploader(
    "Figures / Tables / Supplementary Files",
    accept_multiple_files=True,
    key="supplementary_files"
)

references = st.text_area(
    "References and Bibliography *",
    height=130,
    key="references"
)

# ---------- SUBMISSION ----------
st.markdown("---")

if st.button("✦ Submit Research Paper", key="submit_paper",
             use_container_width=True):

    errors = []

    required_fields = {
        "Research Paper Title": research_title,
        "Research Category": research_category,
        "Abstract": abstract,
        "Research Methodology": methodology,
        "IKS Domain": iks_domain,
        "Author Name": author_name,
        "Author Email": author_email,
        "Institution": author_institution,
        "Department": author_department,
        "Country": author_country,
        "References and Bibliography": references
    }

    for field, value in required_fields.items():
        if not value.strip():
            errors.append(f"{field} is required.")

    if research_type == "Select Research Type":
        errors.append("Please select a Research Type.")

    keyword_list = [k.strip() for k in keywords.split(",") if k.strip()]
    if not 3 <= len(keyword_list) <= 8:
        errors.append("Please enter 3 to 8 keywords.")

    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", author_email):
        errors.append("Please enter a valid Author Email Address.")

    if not research_paper:
        errors.append("Please upload your Research Paper.")

    if research_paper and research_paper.size > 200 * 1024 * 1024:
        errors.append("Research Paper must be smaller than 200 MB.")

    for i, coauthor in enumerate(coauthor_data):
        values = [
            coauthor["name"],
            coauthor["email"],
            coauthor["institution"],
            coauthor["department"],
            coauthor["country"]
        ]
        if any(not v.strip() for v in values):
            errors.append(f"Please complete all required fields for Co-author {i + 1}.")
        elif not re.match(
            r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
            coauthor["email"]
        ):
            errors.append(f"Enter a valid email for Co-author {i + 1}.")

    if errors:
        for error in errors:
            st.error(error)
    else:
        st.success("Your research submission form has passed validation!")
        st.info(
            "The form is ready. Permanent paper storage and submission "
            "database integration will be configured in the next stage."
        )

st.markdown("---")
st.markdown(
    "<center>© 2026 Life Sutra | Research Submission Portal</center>",
    unsafe_allow_html=True
)
