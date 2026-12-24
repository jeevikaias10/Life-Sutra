
import streamlit as st
import re

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Life Sutra | Research Submission",
    page_icon="📚",
    layout="wide"
)

# ==========================================
# SESSION STATE
# ==========================================

if "coauthor_ids" not in st.session_state:
    st.session_state.coauthor_ids = [0]

if "next_coauthor_id" not in st.session_state:
    st.session_state.next_coauthor_id = 1

# ==========================================
# DUSTY BLUE + SOFT PEACH DESIGN
# ==========================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #F5F8FA 0%,
        #EAF2F7 55%,
        #FFF9F5 100%
    );
    color: #38566D;
}

/* Main Content */
.block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
}

/* Compact Header */
.main-header {
    background: linear-gradient(
        120deg,
        #EAF2F7,
        #FCEFE9
    );
    padding: 24px 20px;
    border-radius: 18px;
    text-align: center;
    color: #38566D;
    margin-bottom: 18px;
    box-shadow: 0 5px 18px rgba(56, 86, 109, 0.08);
    border: 1px solid #DCE8EF;
}

.main-header h1 {
    color: #38566D !important;
    font-size: 34px !important;
    font-weight: 800 !important;
    letter-spacing: 3px;
    margin-bottom: 5px;
}

.main-header h2 {
    font-size: 19px !important;
    color: #B77F6B !important;
    font-weight: 600 !important;
    margin-top: 5px;
    margin-bottom: 5px;
}

.main-header p {
    color: #536D7D !important;
    font-size: 13px;
    margin: 5px 0;
}

/* Welcome Message */
.welcome-text {
    background: #FFFFFF;
    padding: 15px 20px;
    border-radius: 13px;
    border: 1px solid #DCE8EF;
    color: #536D7D;
    margin-bottom: 22px;
    font-size: 14px;
    box-shadow: 0 3px 12px rgba(56, 86, 109, 0.05);
}

/* Section Titles */
.section-title {
    background: linear-gradient(
        100deg,
        #DFEBF2,
        #FCEFE9
    );
    color: #38566D;
    padding: 13px 18px;
    border-left: 5px solid #7794A9;
    border-radius: 11px;
    font-size: 19px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 16px;
}

/* Subheadings */
h2, h3 {
    color: #38566D !important;
    font-weight: 700 !important;
}

/* Author Cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #DCE8EF;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(56, 86, 109, 0.06);
    padding: 10px;
}

/* Input Fields */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #FFFFFF !important;
    color: #38566D !important;
    border: 1px solid #CFDDE6 !important;
    border-radius: 10px !important;
    min-height: 42px;
}

/* Input Focus */
.stTextInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #7794A9 !important;
    box-shadow: 0 0 0 3px #EAF2F7 !important;
}

/* Labels */
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label {
    color: #536D7D !important;
    font-weight: 650 !important;
}

/* Select Box */
.stSelectbox div[data-baseweb="select"] {
    background: #FFFFFF !important;
    border-radius: 10px !important;
}

/* File Upload */
[data-testid="stFileUploader"] {
    background: #F7FAFC;
    border: 1.5px dashed #9DB4C4;
    border-radius: 14px;
    padding: 14px;
}

/* Buttons */
.stButton button {
    background: linear-gradient(
        110deg,
        #7794A9,
        #9BB5C5
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 11px !important;
    font-weight: 700 !important;
    min-height: 43px;
    transition: all 0.3s ease;
}

/* Button Hover */
.stButton button:hover {
    background: linear-gradient(
        110deg,
        #536F83,
        #7794A9
    ) !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(56, 86, 109, 0.18);
}

/* Submit Button */
div.st-key-submit_paper button {
    background: linear-gradient(
        110deg,
        #7794A9,
        #B77F6B
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-size: 16px !important;
    font-weight: 800 !important;
    min-height: 50px;
    box-shadow: 0 5px 15px rgba(56, 86, 109, 0.16);
}

/* Checkbox */
.stCheckbox label {
    color: #536D7D !important;
}

/* Divider */
hr {
    border-color: #DCE8EF;
}

/* Footer */
.footer {
    background: linear-gradient(
        120deg,
        #EAF2F7,
        #FCEFE9
    );
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    color: #536D7D;
    margin-top: 25px;
    border: 1px solid #DCE8EF;
}

.footer h3 {
    color: #38566D !important;
    font-size: 19px !important;
}

.footer p {
    color: #7794A9 !important;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# WEBSITE HEADER - ONLY ONCE
# ==========================================

st.markdown("""
<div class="main-header">

    <div style="
        font-size:10px;
        letter-spacing:3px;
        color:#7794A9;
        font-weight:700;">
        ✦ RESEARCH • KNOWLEDGE • EXCELLENCE ✦
    </div>

    <h1>LIFE SUTRA</h1>

    <h2>Where Ideas Create Change.</h2>

    <p>Research Paper Submission & Evaluation Portal</p>

    <p style="font-size:12px !important;">
        📚 Knowledge &nbsp; ✦ &nbsp;
        💡 Innovation &nbsp; ✦ &nbsp;
        🌍 Impact
    </p>

</div>
""", unsafe_allow_html=True)

# ==========================================
# WELCOME MESSAGE
# ==========================================

st.markdown("""
<div class="welcome-text">
    Welcome to <b>Life Sutra</b>.
    Submit your research paper using the form below.
    Let your research create meaningful impact.
</div>
""", unsafe_allow_html=True)

# ==========================================
# 1. RESEARCH DETAILS
# ==========================================

st.markdown(
    '<div class="section-title">📚 1. Research Details</div>',
    unsafe_allow_html=True
)

research_title = st.text_input(
    "Research Paper Title *",
    key="research_title",
    placeholder="Enter your research paper title"
)

research_category = st.text_input(
    "Research Category / Subject Area *",
    key="research_category",
    placeholder="Example: Computer Science, Healthcare, Engineering"
)

abstract = st.text_area(
    "Abstract *",
    height=150,
    key="abstract",
    placeholder="Enter your research abstract..."
)

keywords = st.text_input(
    "Keywords (3–8, separated by commas) *",
    key="keywords",
    placeholder="Example: AI, Machine Learning, Healthcare"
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
    height=110,
    key="methodology",
    placeholder="Describe your research methodology..."
)

iks_domain = st.text_input(
    "Relevant Indian Knowledge System (IKS) Domain *",
    key="iks_domain",
    placeholder="Enter relevant IKS domain"
)

# ==========================================
# 2. MAIN AUTHOR INFORMATION
# ==========================================

st.markdown(
    '<div class="section-title">👤 2. Author Information</div>',
    unsafe_allow_html=True
)

st.markdown("### Main Author Details")

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:

        author_name = st.text_input(
            "Full Name *",
            key="author_name",
            placeholder="Enter full name"
        )

        author_email = st.text_input(
            "Email Address *",
            key="author_email",
            placeholder="Enter email address"
        )

        author_institution = st.text_input(
            "Institution / Organization *",
            key="author_institution",
            placeholder="Enter institution name"
        )

    with col2:

        author_department = st.text_input(
            "Department *",
            key="author_department",
            placeholder="Enter department"
        )

        author_country = st.text_input(
            "Country *",
            value="India",
            key="author_country"
        )

        author_orcid = st.text_input(
            "ORCID ID (Optional)",
            key="author_orcid",
            placeholder="Enter ORCID ID"
        )

# ==========================================
# 3. CO-AUTHOR INFORMATION
# ==========================================

st.markdown(
    '<div class="section-title">👥 3. Co-Author Information</div>',
    unsafe_allow_html=True
)

st.caption(
    "Add multiple co-authors. Each co-author has the same details as the main author."
)

if st.button("＋ Add Co-author", key="add_coauthor"):

    new_id = st.session_state.next_coauthor_id

    st.session_state.coauthor_ids.append(new_id)

    st.session_state.next_coauthor_id += 1

    st.rerun()

coauthor_data = []

for i, coauthor_id in enumerate(st.session_state.coauthor_ids):

    with st.container(border=True):

        st.markdown(f"### Co-author {i + 1}")

        col1, col2 = st.columns(2)

        with col1:

            c_name = st.text_input(
                "Full Name *",
                key=f"co_name_{coauthor_id}",
                placeholder="Enter full name"
            )

            c_email = st.text_input(
                "Email Address *",
                key=f"co_email_{coauthor_id}",
                placeholder="Enter email address"
            )

            c_institution = st.text_input(
                "Institution / Organization *",
                key=f"co_institution_{coauthor_id}",
                placeholder="Enter institution"
            )

        with col2:

            c_department = st.text_input(
                "Department *",
                key=f"co_department_{coauthor_id}",
                placeholder="Enter department"
            )

            c_country = st.text_input(
                "Country *",
                value="India",
                key=f"co_country_{coauthor_id}"
            )

            c_orcid = st.text_input(
                "ORCID ID (Optional)",
                key=f"co_orcid_{coauthor_id}",
                placeholder="Enter ORCID ID"
            )

        coauthor_data.append({
            "name": c_name,
            "email": c_email,
            "institution": c_institution,
            "department": c_department,
            "country": c_country,
            "orcid": c_orcid
        })

        if st.button(
            f"🗑 Delete Co-author {i + 1}",
            key=f"delete_co_{coauthor_id}"
        ):

            st.session_state.coauthor_ids.remove(coauthor_id)

            st.rerun()

# ==========================================
# 4. MANUSCRIPT UPLOAD
# ==========================================

st.markdown(
    '<div class="section-title">📄 4. Manuscript Upload</div>',
    unsafe_allow_html=True
)

st.markdown("### Upload Your Research Paper")

research_paper = st.file_uploader(
    "Research Paper Upload (PDF/DOCX) *",
    type=["pdf", "docx"],
    key="research_paper"
)

st.caption(
    "Accepted formats: PDF and DOCX. Maximum intended file size: 200 MB, subject to Streamlit configuration."
)

st.markdown("### Supplementary Materials")

supplementary_files = st.file_uploader(
    "Figures / Tables / Supplementary Files",
    accept_multiple_files=True,
    key="supplementary_files"
)

references = st.text_area(
    "References and Bibliography *",
    height=130,
    key="references",
    placeholder="Enter references and bibliography..."
)

# ==========================================
# 5. SUBMISSION
# ==========================================

st.markdown("---")

st.markdown("""
<h2 style="text-align:center;">
    Ready to Submit Your Research?
</h2>

<p style="text-align:center;color:#7794A9;">
    Review your details before submitting your manuscript.
</p>
""", unsafe_allow_html=True)

if st.button(
    "✦ Submit Research Paper",
    key="submit_paper",
    use_container_width=True
):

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

    keyword_list = [
        k.strip()
        for k in keywords.split(",")
        if k.strip()
    ]

    if not 3 <= len(keyword_list) <= 8:
        errors.append("Please enter 3 to 8 keywords.")

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if author_email.strip() and not re.match(
        email_pattern,
        author_email.strip()
    ):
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

            errors.append(
                f"Please complete all required fields for Co-author {i + 1}."
            )

        elif not re.match(
            email_pattern,
            coauthor["email"].strip()
        ):

            errors.append(
                f"Enter a valid email for Co-author {i + 1}."
            )

    if errors:

        st.error("Please correct the following details:")

        for error in errors:
            st.warning(error)

    else:

        st.success(
            "Your research submission form has passed validation!"
        )

        st.info(
            "Your form is ready. Permanent paper storage and "
            "submission database integration will be configured "
            "in the next stage."
        )

        st.markdown("### Submission Preview")

        st.write("**Paper Title:**", research_title)
        st.write("**Research Category:**", research_category)
        st.write("**Research Type:**", research_type)
        st.write("**Main Author:**", author_name)
        st.write("**Author Email:**", author_email)
        st.write("**Institution:**", author_institution)
        st.write("**Keywords:**", ", ".join(keyword_list))
        st.write("**Manuscript:**", research_paper.name)
        st.write("**Number of Co-authors:**", len(coauthor_data))

# ==========================================
# FOOTER
# ==========================================

footer_html = """
<div class="footer">
    <h3>✦ LIFE SUTRA</h3>
    <p>Empowering Research | Inspiring Innovation</p>
    <p>© 2026 Life Sutra. All Rights Reserved.</p>
</div>
"""

st.markdown(footer_html, unsafe_allow_html=True)
