
import streamlit as st
from datetime import datetime

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Life Sutra | Research Submission",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# SESSION STATE
# ==========================================

if "coauthors" not in st.session_state:
    st.session_state.coauthors = 1

if "submission_success" not in st.session_state:
    st.session_state.submission_success = False

# ==========================================
# CUSTOM CSS - MODERN PURPLE & WHITE
# ==========================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #F8F5FF 0%,
        #F0E9FF 45%,
        #FFFFFF 100%
    );
}

/* Main Layout */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Header */
.hero {
    background: linear-gradient(
        120deg,
        #281344,
        #58308B,
        #8754C7
    );
    padding: 38px;
    border-radius: 24px;
    color: white;
    margin-bottom: 30px;
    box-shadow: 0 12px 30px rgba(65, 35, 105, 0.22);
}

.hero h1 {
    color: white !important;
    font-size: 40px !important;
    font-weight: 850 !important;
    margin-bottom: 8px;
}

.hero p {
    color: #E9DCFF !important;
    font-size: 16px;
}

/* Section Cards */
.section-card {
    background: white;
    padding: 24px;
    border-radius: 20px;
    border: 1px solid #E4D7F7;
    box-shadow: 0 7px 24px rgba(81, 39, 131, 0.08);
    margin-bottom: 18px;
}

/* Headings */
h1, h2, h3 {
    color: #45216F !important;
    font-weight: 750 !important;
}

.section-heading {
    color: #58308B;
    font-size: 23px;
    font-weight: 750;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #89779F;
    font-size: 13px;
    margin-bottom: 20px;
}

/* Input Fields */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #FBF9FF !important;
    border: 1px solid #DCCBF2 !important;
    border-radius: 11px !important;
    color: #35204F !important;
    min-height: 43px;
}

/* Input Focus */
.stTextInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #8754C7 !important;
    box-shadow: 0 0 0 3px #EDE2FF !important;
}

/* Labels */
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stRadio label,
.stFileUploader label,
.stDateInput label {
    color: #58358A !important;
    font-weight: 650 !important;
}

/* Select Boxes */
.stSelectbox div[data-baseweb="select"] {
    background: #FBF9FF !important;
    border-radius: 11px !important;
}

/* Upload Section */
[data-testid="stFileUploader"] {
    background: #F9F5FF;
    border: 1.5px dashed #A987D6;
    border-radius: 16px;
    padding: 15px;
}

/* Buttons */
.stButton button {
    background: linear-gradient(
        110deg,
        #603399,
        #9561D5
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    min-height: 43px;
    transition: all 0.3s ease;
}

.stButton button:hover {
    background: linear-gradient(
        110deg,
        #45216F,
        #7541B5
    ) !important;
    transform: translateY(-2px);
    box-shadow: 0 7px 18px rgba(117, 65, 200, 0.25);
}

/* Submit Button */
div.st-key-submit_paper button {
    background: linear-gradient(
        110deg,
        #49217A,
        #9554DF
    ) !important;
    color: white !important;
    min-height: 55px;
    font-size: 17px !important;
    border-radius: 14px !important;
    width: 100%;
}

/* Divider */
hr {
    border-color: #E7DDF5;
}

/* Footer */
.footer {
    text-align: center;
    color: #806B99;
    padding: 25px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# WEBSITE HEADER
# ==========================================

st.markdown("""
<div class="hero">

    <h1>✦ Life Sutra</h1>

    <p>
        Empowering Research. Inspiring Innovation.
        Creating Knowledge for a Better Future.
    </p>

    <div style="
        background:rgba(255,255,255,0.13);
        padding:12px 18px;
        border-radius:12px;
        display:inline-block;
        margin-top:12px;
    ">
        <b>Research Paper Submission Portal</b>
    </div>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<h2 style="text-align:center;">
Submit Your Research Paper
</h2>
<p style="text-align:center;color:#89779F;">
Complete the information below to submit your manuscript.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# 1. RESEARCH DETAILS
# ==========================================

st.markdown("""
<div class="section-card">
<div class="section-heading">📚 1. Research Details</div>
<div class="section-subtitle">
Provide the basic information about your research paper.
</div>
</div>
""", unsafe_allow_html=True)

research_title = st.text_input(
    "Research Paper Title *",
    placeholder="Enter your research paper title"
)

col1, col2 = st.columns(2)

with col1:
    research_category = st.selectbox(
        "Research Category / Subject Area *",
        [
            "Select Category",
            "Engineering and Technology",
            "Computer Science",
            "Artificial Intelligence",
            "Management",
            "Science",
            "Healthcare",
            "Education",
            "Social Sciences",
            "Environmental Studies",
            "Other"
        ]
    )

with col2:
    research_type = st.selectbox(
        "Research Type *",
        [
            "Select Research Type",
            "Original Research",
            "Review Paper",
            "Case Study",
            "Survey Paper",
            "Short Communication",
            "Methodological Research"
        ]
    )

abstract = st.text_area(
    "Abstract *",
    placeholder="Enter your research abstract...",
    height=160
)

keywords = st.text_input(
    "Keywords *",
    placeholder="Enter 3–8 keywords separated by commas"
)

# ==========================================
# 2. MAIN AUTHOR DETAILS
# ==========================================

st.markdown("---")

st.markdown("""
<div class="section-card">
<div class="section-heading">👤 2. Main Author Information</div>
<div class="section-subtitle">
Enter the details of the primary research author.
</div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    author_name = st.text_input(
        "Author Full Name *",
        placeholder="Enter full name"
    )

    author_email = st.text_input(
        "Author Email Address *",
        placeholder="example@email.com"
    )

    author_phone = st.text_input(
        "Contact Number",
        placeholder="Enter contact number"
    )

with col2:
    author_institution = st.text_input(
        "Institution / Organization *",
        placeholder="College or University"
    )

    author_department = st.text_input(
        "Department",
        placeholder="Enter department"
    )

    author_designation = st.text_input(
        "Designation",
        placeholder="Professor / Student / Research Scholar"
    )

author_address = st.text_area(
    "Institution Address",
    placeholder="Enter complete institutional address",
    height=80
)

# ==========================================
# 3. CO-AUTHOR DETAILS
# ==========================================

st.markdown("---")

st.markdown("""
<div class="section-card">
<div class="section-heading">👥 3. Co-Author Information</div>
<div class="section-subtitle">
Add details of all additional research contributors.
</div>
</div>
""", unsafe_allow_html=True)

if st.button("＋ Add Co-Author", key="add_coauthor"):
    st.session_state.coauthors += 1

if st.session_state.coauthors > 0:

    for i in range(st.session_state.coauthors):

        st.markdown(f"**Co-Author {i + 1}**")

        col1, col2 = st.columns(2)

        with col1:
            st.text_input(
                f"Full Name - Co-Author {i + 1}",
                key=f"co_name_{i}",
                placeholder="Enter full name"
            )

            st.text_input(
                f"Email - Co-Author {i + 1}",
                key=f"co_email_{i}",
                placeholder="Enter email address"
            )

        with col2:
            st.text_input(
                f"Institution - Co-Author {i + 1}",
                key=f"co_institution_{i}",
                placeholder="Enter institution"
            )

            st.text_input(
                f"Department - Co-Author {i + 1}",
                key=f"co_department_{i}",
                placeholder="Enter department"
            )

        if st.button(
            f"✕ Delete Co-Author {i + 1}",
            key=f"delete_coauthor_{i}"
        ):
            for key in [
                f"co_name_{i}",
                f"co_email_{i}",
                f"co_institution_{i}",
                f"co_department_{i}"
            ]:
                st.session_state.pop(key, None)

            st.session_state.coauthors -= 1
            st.rerun()

        st.markdown("---")

# ==========================================
# 4. MANUSCRIPT UPLOAD
# ==========================================

st.markdown("""
<div class="section-card">
<div class="section-heading">📄 4. Manuscript Upload</div>
<div class="section-subtitle">
Upload your original research manuscript.
</div>
</div>
""", unsafe_allow_html=True)

manuscript = st.file_uploader(
    "Upload Research Manuscript *",
    type=["pdf", "docx"],
    help="Accepted formats: PDF and DOCX"
)

st.caption("Maximum file size: 200 MB (subject to Streamlit configuration).")

supplementary_files = st.file_uploader(
    "Supplementary Files (Optional)",
    type=["pdf", "docx", "xlsx", "csv", "png", "jpg"],
    accept_multiple_files=True
)

# ==========================================
# 5. REFERENCES
# ==========================================

st.markdown("---")

st.markdown("""
<div class="section-card">
<div class="section-heading">📖 5. References</div>
<div class="section-subtitle">
Provide the references used in your research paper.
</div>
</div>
""", unsafe_allow_html=True)

references = st.text_area(
    "Research References",
    placeholder="Enter your references here...",
    height=130
)

# ==========================================
# 6. DECLARATION
# ==========================================

st.markdown("---")

st.markdown("""
<div class="section-card">
<div class="section-heading">✓ 6. Declaration</div>
<div class="section-subtitle">
Confirm the originality and accuracy of your submission.
</div>
</div>
""", unsafe_allow_html=True)

declaration = st.checkbox(
    "I confirm that this research paper is my original work "
    "and that all information provided is accurate."
)

# ==========================================
# 7. SUBMISSION
# ==========================================

st.markdown("---")

st.markdown("""
<h2 style="text-align:center;color:#58308B;">
Ready to Submit Your Research?
</h2>
<p style="text-align:center;color:#89779F;">
Review your details before submitting your manuscript.
</p>
""", unsafe_allow_html=True)

if st.button(
    "✦  SUBMIT RESEARCH PAPER",
    key="submit_paper",
    use_container_width=True
):

    errors = []

    if not research_title.strip():
        errors.append("Research paper title is required.")

    if research_category == "Select Category":
        errors.append("Please select a research category.")

    if research_type == "Select Research Type":
        errors.append("Please select a research type.")

    if not abstract.strip():
        errors.append("Abstract is required.")

    keyword_list = [
        k.strip() for k in keywords.split(",") if k.strip()
    ]

    if not 3 <= len(keyword_list) <= 8:
        errors.append("Please enter between 3 and 8 keywords.")

    if not author_name.strip():
        errors.append("Main author name is required.")

    if not author_email.strip() or "@" not in author_email:
        errors.append("Please enter a valid author email.")

    if not author_institution.strip():
        errors.append("Author institution is required.")

    if manuscript is None:
        errors.append("Please upload your research manuscript.")

    if not declaration:
        errors.append("Please accept the declaration.")

    if errors:
        st.error("Please correct the following details:")
        for error in errors:
            st.write("• " + error)

    else:

        st.success("Your submission details have passed validation!")

        st.info(
            "Your form is ready. Permanent submission storage "
            "and database integration are not connected yet."
        )

        st.markdown("### Submission Preview")

        st.write("**Paper Title:**", research_title)
        st.write("**Research Category:**", research_category)
        st.write("**Research Type:**", research_type)
        st.write("**Main Author:**", author_name)
        st.write("**Author Email:**", author_email)
        st.write("**Institution:**", author_institution)
        st.write("**Manuscript:**", manuscript.name)
        st.write("**Submitted for validation:**",
                 datetime.now().strftime("%d-%m-%Y %H:%M"))

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div class="footer">

    <h3 style="color:#58308B;">✦ Life Sutra</h3>

    <p>
        Empowering Research | Inspiring Innovation
    </p>

    <p>
        © 2026 Life Sutra. All Rights Reserved.
    </p>

</div>
""", unsafe_allow_html=True)
