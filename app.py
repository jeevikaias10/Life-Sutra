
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
# MODERN PURPLE & WHITE DESIGN
# ==========================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #FAF8FF 0%,
        #F1EAFE 45%,
        #FFFFFF 100%
    );
    color: #302044;
}

/* Main Content */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Header */
.main-header {
    background: linear-gradient(
        120deg,
        #24113F 0%,
        #563087 55%,
        #9561D5 100%
    );
    padding: 42px 30px;
    border-radius: 24px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 12px 35px rgba(75, 35, 120, 0.22);
}

.main-header h1 {
    color: #FFFFFF !important;
    font-size: 42px !important;
    font-weight: 850 !important;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.main-header p {
    color: #EDE3FF !important;
    font-size: 16px;
}

/* Welcome Message */
.welcome-text {
    background: rgba(255,255,255,0.85);
    padding: 18px 22px;
    border-radius: 15px;
    border: 1px solid #E6D9F7;
    color: #58358A;
    margin-bottom: 25px;
    font-size: 15px;
}

/* Section Titles */
.section-title {
    background: linear-gradient(
        100deg,
        #E9DDFB,
        #F5F0FF
    );
    color: #43216F;
    padding: 16px 20px;
    border-left: 6px solid #7541C8;
    border-radius: 12px;
    font-size: 21px;
    font-weight: 750;
    margin-top: 28px;
    margin-bottom: 18px;
    box-shadow: 0 4px 12px rgba(91, 52, 145, 0.06);
}

/* Subheadings */
h2, h3 {
    color: #58308B !important;
    font-weight: 750 !important;
}

/* Main Author and Co-author Cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E5D8F5;
    border-radius: 17px;
    box-shadow: 0 5px 20px rgba(81, 39, 131, 0.07);
    padding: 10px;
}

/* Input Fields */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #FBF9FF !important;
    color: #35204F !important;
    border: 1px solid #DCCBF2 !important;
    border-radius: 11px !important;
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
.stFileUploader label {
    color: #58358A !important;
    font-weight: 650 !important;
}

/* Select Box */
.stSelectbox div[data-baseweb="select"] {
    background: #FBF9FF !important;
    border-radius: 11px !important;
}

/* File Upload */
[data-testid="stFileUploader"] {
    background: #F9F5FF;
    border: 1.5px dashed #A987D6;
    border-radius: 16px;
    padding: 16px;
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
    min-height: 45px;
    transition: all 0.3s ease;
}

/* Button Hover */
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
        #9654DF
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    font-size: 17px !important;
    font-weight: 800 !important;
    min-height: 55px;
    box-shadow: 0 7px 20px rgba(117, 65, 200, 0.25);
}

/* Checkbox */
.stCheckbox label {
    color: #58358A !important;
}

/* Divider */
hr {
    border-color: #E7DDF5;
}

/* Footer */
.footer {
    background: #281344;
    padding: 28px;
    border-radius: 18px;
    text-align: center;
    color: #E9DDF2;
    margin-top: 30px;
}

.footer h3 {
    color: #FFFFFF !important;
}

.footer p {
    color: #DCCBF2 !important;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# WEBSITE HEADER
# ==========================================

st.markdown("""
<div class="main-header">

    <h1>✦ LIFE SUTRA</h1>

    <p>Research Paper Submission Portal</p>

    <p>
        Share Knowledge • Inspire Research • Create Impact
    </p>

</div>
""", unsafe_allow_html=True)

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

# ADD CO-AUTHOR

if st.button("＋ Add Co-author", key="add_coauthor"):

    new_id = st.session_state.next_coauthor_id

    st.session_state.coauthor_ids.append(new_id)

    st.session_state.next_coauthor_id += 1

    st.rerun()

coauthor_data = []

# DISPLAY CO-AUTHORS

for i, coauthor_id in enumerate(
    st.session_state.coauthor_ids
):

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

        # DELETE SPECIFIC CO-AUTHOR

        if st.button(
            f"🗑 Delete Co-author {i + 1}",
            key=f"delete_co_{coauthor_id}"
        ):

            st.session_state.coauthor_ids.remove(
                coauthor_id
            )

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

st.caption("Accepted formats: PDF and DOCX. Maximum intended file size: 200 MB, subject to Streamlit configuration.")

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

<p style="text-align:center;color:#89779F;">
    Review your details before submitting your manuscript.
</p>
""", unsafe_allow_html=True)

if st.button(
    "✦ Submit Research Paper",
    key="submit_paper",
    use_container_width=True
):

    errors = []

    # REQUIRED FIELDS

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

            errors.append(
                f"{field} is required."
            )

    # RESEARCH TYPE VALIDATION

    if research_type == "Select Research Type":

        errors.append(
            "Please select a Research Type."
        )

    # KEYWORDS VALIDATION

    keyword_list = [
        k.strip()
        for k in keywords.split(",")
        if k.strip()
    ]

    if not 3 <= len(keyword_list) <= 8:

        errors.append(
            "Please enter 3 to 8 keywords."
        )

    # MAIN AUTHOR EMAIL VALIDATION

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if author_email.strip() and not re.match(
        email_pattern,
        author_email.strip()
    ):

        errors.append(
            "Please enter a valid Author Email Address."
        )

    # MANUSCRIPT VALIDATION

    if not research_paper:

        errors.append(
            "Please upload your Research Paper."
        )

    if research_paper and research_paper.size > 200 * 1024 * 1024:

        errors.append(
            "Research Paper must be smaller than 200 MB."
        )

    # CO-AUTHOR VALIDATION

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

    # DISPLAY VALIDATION RESULTS

    if errors:

        st.error(
            "Please correct the following details:"
        )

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

        st.write(
            "**Number of Co-authors:**",
            len(coauthor_data)
        )

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">

    <h3>✦ LIFE SUTRA</h3>

    <p>
        Empowering Research | Inspiring Innovation
    </p>

    <p>
        © 2026 Life Sutra. All Rights Reserved.
    </p>

</div>
""", unsafe_allow_html=True)
