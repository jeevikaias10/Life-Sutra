
import streamlit as st
import re

# ---------- PAGE CONFIGURATION ----------
st.set_page_config(
    page_title="Life Sutra | Research Submission",
    page_icon="📚",
    layout="wide"
)

# ---------- DESIGN / CSS ----------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #F1F7FA, #FFF5F0);
    color: #263D4A;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* HEADER */
.main-header {
    background: linear-gradient(120deg, #245B78, #367F91, #D77D68);
    padding: 30px 20px;
    border-radius: 18px;
    text-align: center;
    color: #FFFFFF;
    margin-bottom: 22px;
    box-shadow: 0 6px 20px rgba(36, 91, 120, 0.20);
    border: 1px solid #DCE8EF;
}

.main-header h1 {
    color: #FFFFFF !important;
    font-size: 42px !important;
    font-weight: 800 !important;
    letter-spacing: 4px;
    margin: 10px 0;
}

.main-header h2 {
    color: #FFE0D2 !important;
    font-size: 22px !important;
    font-weight: 600 !important;
    margin: 8px 0;
}

.main-header p {
    color: #FFFFFF !important;
    font-size: 15px !important;
    margin: 8px 0;
}

.main-header .header-tagline {
    color: #FFF0E8 !important;
    font-size: 14px !important;
    font-weight: 600;
}

/* SECTION HEADINGS */
.section-heading {
    background: linear-gradient(90deg, #245B78, #367F91);
    color: white;
    padding: 12px 18px;
    border-radius: 10px;
    font-size: 19px;
    font-weight: 700;
    margin-top: 22px;
    margin-bottom: 15px;
}

/* INPUT FIELDS */
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label,
.stMultiSelect label {
    color: #294E63 !important;
    font-weight: 600 !important;
}

.stTextInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    border: 1px solid #B7CEDB !important;
    border-radius: 8px !important;
    color: #263D4A !important;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border-radius: 8px !important;
}

/* BUTTONS */
.stButton > button {
    background: linear-gradient(100deg, #245B78, #367F91);
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 9px 22px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #D77D68, #C76555);
    color: white !important;
    border: none;
}

/* SUBMIT BUTTON */
.stButton > button[kind="primary"] {
    background: linear-gradient(100deg, #D16F5E, #E18C72);
    color: white !important;
    font-size: 17px;
    font-weight: 800;
    border-radius: 10px;
    padding: 12px 30px;
}

/* INFO BOXES */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* FOOTER */
.footer {
    background: linear-gradient(120deg, #245B78, #367F91);
    padding: 22px;
    border-radius: 14px;
    text-align: center;
    margin-top: 35px;
    color: white;
}

.footer h3 {
    color: white !important;
    letter-spacing: 3px;
    margin-bottom: 8px;
}

.footer p {
    color: #FCEDE7 !important;
    font-size: 13px;
    margin: 5px;
}

hr {
    border-color: #D7E4EA;
}

</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown("""
<div class="main-header">

    <div style="
        font-size:12px;
        letter-spacing:3px;
        color:#FFFFFF;
        font-weight:700;">
        ✦ RESEARCH • KNOWLEDGE • EXCELLENCE ✦
    </div>

    <h1>LIFE SUTRA</h1>

    <h2>Where Ideas Create Change.</h2>

    <p>Research Paper Submission & Evaluation Portal</p>

    <p class="header-tagline">
        📚 Knowledge &nbsp; ✦ &nbsp;
        💡 Innovation &nbsp; ✦ &nbsp;
        🌍 Impact
    </p>

</div>
""", unsafe_allow_html=True)


st.markdown("""
<p style="text-align:center; color:#526F80; font-size:15px;">
Welcome to Life Sutra. Submit your research work for evaluation.
</p>
""", unsafe_allow_html=True)


# ---------- SESSION STATE FOR CO-AUTHORS ----------
if "coauthor_ids" not in st.session_state:
    st.session_state.coauthor_ids = [0]

if "next_coauthor_id" not in st.session_state:
    st.session_state.next_coauthor_id = 1


# ---------- VALIDATION FUNCTION ----------
def valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email.strip()) is not None


# ---------- RESEARCH DETAILS ----------
st.markdown(
    '<div class="section-heading">📘 Research Paper Details</div>',
    unsafe_allow_html=True
)

paper_title = st.text_input(
    "Research Paper Title *",
    key="paper_title"
)

research_category = st.text_input(
    "Research Category / Subject Area *",
    key="research_category"
)

abstract = st.text_area(
    "Abstract *",
    height=150,
    key="abstract"
)

keywords = st.text_input(
    "Keywords *",
    placeholder="Enter 3 to 8 keywords separated by commas",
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
    ],
    key="research_type"
)

methodology = st.text_area(
    "Research Methodology *",
    height=100,
    key="methodology"
)

iks_domain = st.selectbox(
    "Relevant Indian Knowledge System (IKS) Domain",
    [
        "Select IKS Domain",
        "Vedic Knowledge",
        "Ayurveda",
        "Yoga",
        "Indian Mathematics",
        "Indian Astronomy",
        "Indian Philosophy",
        "Arts and Literature",
        "Other / Not Applicable"
    ],
    key="iks_domain"
)


# ---------- MAIN AUTHOR ----------
st.markdown(
    '<div class="section-heading">👤 Main Author Details</div>',
    unsafe_allow_html=True
)

author_col1, author_col2 = st.columns(2)

with author_col1:
    author_name = st.text_input(
        "Main Author Full Name *",
        key="author_name"
    )

    author_email = st.text_input(
        "Main Author Email Address *",
        key="author_email"
    )

    author_institution = st.text_input(
        "Institution / Organization *",
        key="author_institution"
    )

with author_col2:
    author_department = st.text_input(
        "Department *",
        key="author_department"
    )

    author_country = st.text_input(
        "Country",
        value="India",
        key="author_country"
    )

    author_orcid = st.text_input(
        "ORCID ID (Optional)",
        key="author_orcid"
    )


# ---------- CO-AUTHORS ----------
st.markdown(
    '<div class="section-heading">👥 Co-Author Details</div>',
    unsafe_allow_html=True
)

st.write(
    "Add co-author details below. You can add multiple co-authors."
)

coauthors = []

for index, coauthor_id in enumerate(st.session_state.coauthor_ids):

    st.markdown(f"**Co-Author {index + 1}**")

    col1, col2 = st.columns(2)

    with col1:
        co_name = st.text_input(
            "Full Name",
            key=f"co_name_{coauthor_id}"
        )

        co_email = st.text_input(
            "Email Address",
            key=f"co_email_{coauthor_id}"
        )

        co_institution = st.text_input(
            "Institution / Organization",
            key=f"co_institution_{coauthor_id}"
        )

    with col2:
        co_department = st.text_input(
            "Department",
            key=f"co_department_{coauthor_id}"
        )

        co_country = st.text_input(
            "Country",
            value="India",
            key=f"co_country_{coauthor_id}"
        )

        co_orcid = st.text_input(
            "ORCID ID (Optional)",
            key=f"co_orcid_{coauthor_id}"
        )

    coauthors.append({
        "name": co_name,
        "email": co_email,
        "institution": co_institution,
        "department": co_department,
        "country": co_country,
        "orcid": co_orcid
    })

    if len(st.session_state.coauthor_ids) > 1:
        if st.button(
            f"Remove Co-Author {index + 1}",
            key=f"remove_coauthor_{coauthor_id}"
        ):
            st.session_state.coauthor_ids.remove(coauthor_id)
            st.rerun()

    st.markdown("---")


if st.button("➕ Add Another Co-Author"):
    new_id = st.session_state.next_coauthor_id
    st.session_state.coauthor_ids.append(new_id)
    st.session_state.next_coauthor_id += 1
    st.rerun()


# ---------- FILE UPLOAD ----------
st.markdown(
    '<div class="section-heading">📂 Manuscript & Supplementary Files</div>',
    unsafe_allow_html=True
)

manuscript = st.file_uploader(
    "Upload Research Manuscript * (PDF or DOCX, Maximum 200 MB)",
    type=["pdf", "docx"],
    key="manuscript"
)

supplementary_files = st.file_uploader(
    "Upload Supplementary Files (Optional)",
    accept_multiple_files=True,
    key="supplementary_files"
)


# ---------- REFERENCES ----------
st.markdown(
    '<div class="section-heading">📚 References & Bibliography</div>',
    unsafe_allow_html=True
)

references = st.text_area(
    "References and Bibliography *",
    height=130,
    placeholder="Enter your references and bibliography here...",
    key="references"
)


# ---------- DECLARATION ----------
st.markdown(
    '<div class="section-heading">📋 Declaration</div>',
    unsafe_allow_html=True
)

declaration = st.checkbox(
    "I confirm that the submitted research paper is my original work and that all sources have been properly acknowledged."
)


# ---------- SUBMISSION ----------
st.markdown("---")

submit_col1, submit_col2, submit_col3 = st.columns([1, 2, 1])

with submit_col2:
    submit_button = st.button(
        "📩 SUBMIT RESEARCH PAPER",
        type="primary",
        use_container_width=True
    )


if submit_button:

    errors = []

    # Required field validation
    if not paper_title.strip():
        errors.append("Please enter the Research Paper Title.")

    if not research_category.strip():
        errors.append("Please enter the Research Category.")

    if not abstract.strip():
        errors.append("Please enter the Abstract.")

    if not keywords.strip():
        errors.append("Please enter Keywords.")
    else:
        keyword_list = [
            item.strip()
            for item in keywords.split(",")
            if item.strip()
        ]

        if not 3 <= len(keyword_list) <= 8:
            errors.append("Please enter between 3 and 8 keywords.")

    if research_type == "Select Research Type":
        errors.append("Please select a Research Type.")

    if not methodology.strip():
        errors.append("Please enter the Research Methodology.")

    if not author_name.strip():
        errors.append("Please enter the Main Author Name.")

    if not author_email.strip():
        errors.append("Please enter the Main Author Email.")
    elif not valid_email(author_email):
        errors.append("Please enter a valid Main Author Email.")

    if not author_institution.strip():
        errors.append("Please enter the Main Author Institution.")

    if not author_department.strip():
        errors.append("Please enter the Main Author Department.")

    if not references.strip():
        errors.append("Please enter References and Bibliography.")

    # Co-author validation
    for number, coauthor in enumerate(coauthors, start=1):

        details = [
            coauthor["name"],
            coauthor["email"],
            coauthor["institution"],
            coauthor["department"],
            coauthor["orcid"]
        ]

        has_any_details = any(value.strip() for value in details)

        if has_any_details:
            if not coauthor["name"].strip():
                errors.append(
                    f"Please enter the name of Co-Author {number}."
                )

            if not coauthor["email"].strip():
                errors.append(
                    f"Please enter the email of Co-Author {number}."
                )
            elif not valid_email(coauthor["email"]):
                errors.append(
                    f"Please enter a valid email for Co-Author {number}."
                )

            if not coauthor["institution"].strip():
                errors.append(
                    f"Please enter the institution of Co-Author {number}."
                )

            if not coauthor["department"].strip():
                errors.append(
                    f"Please enter the department of Co-Author {number}."
                )

    # Manuscript validation
    if manuscript is None:
        errors.append("Please upload your Research Manuscript.")
    elif manuscript.size > 200 * 1024 * 1024:
        errors.append("Manuscript size must not exceed 200 MB.")

    if not declaration:
        errors.append("Please accept the Declaration before submitting.")

    # Show errors
    if errors:
        st.error("Please correct the following errors:")

        for error in errors:
            st.warning(error)

    else:

        st.success("🎉 Your research submission has passed the form validation!")

        st.markdown(
            '<div class="section-heading">📑 Submission Preview</div>',
            unsafe_allow_html=True
        )

        st.subheader("Research Details")

        st.write("**Paper Title:**", paper_title)
        st.write("**Research Category:**", research_category)
        st.write("**Research Type:**", research_type)
        st.write("**Abstract:**", abstract)
        st.write("**Keywords:**", keywords)
        st.write("**Methodology:**", methodology)
        st.write("**IKS Domain:**", iks_domain)

        st.subheader("Main Author")

        st.write("**Name:**", author_name)
        st.write("**Email:**", author_email)
        st.write("**Institution:**", author_institution)
        st.write("**Department:**", author_department)
        st.write("**Country:**", author_country)
        st.write("**ORCID:**", author_orcid or "Not provided")

        if any(
            any(value.strip() for value in [
                co["name"],
                co["email"],
                co["institution"],
                co["department"],
                co["orcid"]
            ])
            for co in coauthors
        ):
            st.subheader("Co-Authors")

            for number, coauthor in enumerate(coauthors, start=1):
                if coauthor["name"].strip():
                    st.write(f"**Co-Author {number}:**")
                    st.write("Name:", coauthor["name"])
                    st.write("Email:", coauthor["email"])
                    st.write("Institution:", coauthor["institution"])
                    st.write("Department:", coauthor["department"])
                    st.write("Country:", coauthor["country"])
                    st.write("ORCID:", coauthor["orcid"] or "Not provided")

        st.subheader("Uploaded Files")

        st.write("**Manuscript:**", manuscript.name)

        if supplementary_files:
            st.write("**Supplementary Files:**")

            for file in supplementary_files:
                st.write("•", file.name)

        st.subheader("References & Bibliography")
        st.write(references)

        st.info(
            "Important: This version validates the submission and displays "
            "a preview. It does not yet permanently save the paper or its "
            "details to a database."
        )


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    <h3>✦ LIFE SUTRA ✦</h3>
    <p>Empowering Research | Inspiring Innovation</p>
    <p>© 2026 Life Sutra. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
