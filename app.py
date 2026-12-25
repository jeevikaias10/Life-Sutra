
import traceback
import streamlit as st
import re
import uuid
import boto3
import os
import psycopg

from datetime import datetime, timezone
from botocore.config import Config


# ---------- PAGE SETTINGS ----------
st.set_page_config(
    page_title="Life Sutra | Research Submission",
    page_icon="📚",
    layout="wide"
)


# ---------- SESSION STATE ----------
if "coauthors" not in st.session_state:
    st.session_state.coauthors = 1


# ---------- CSS DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #F1F7FA;
    color: #263D4A;
}

.main-header {
    background: linear-gradient(120deg, #245B78, #367F91);
    padding: 35px 20px;
    border-radius: 18px;
    text-align: center;
    color: white;
    margin-bottom: 30px;
    box-shadow: 0 5px 18px rgba(36, 91, 120, 0.15);
}

.header-top {
    font-size: 11px;
    letter-spacing: 3px;
    color: #DCECF1;
    font-weight: 700;
    margin-bottom: 12px;
}

.main-header h1 {
    color: white !important;
    font-size: 42px !important;
    font-weight: 800 !important;
    letter-spacing: 3px;
    margin: 5px 0;
}

.main-header h2 {
    color: #FFE2D8 !important;
    font-size: 21px !important;
    font-weight: 500 !important;
    margin-top: 8px;
}

.main-header p {
    color: white !important;
    font-size: 15px;
}

.header-tagline {
    font-size: 13px !important;
    letter-spacing: 1px;
    color: #FFE2D8 !important;
    font-weight: 600;
}

.section-heading {
    background: #E2EEF3;
    border-left: 5px solid #367F91;
    padding: 12px 16px;
    border-radius: 8px;
    color: #245B78;
    font-size: 20px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 18px;
}

.field-label {
    font-weight: 600;
    color: #294E63;
    margin-bottom: 5px;
    font-size: 15px;
}

.required-star {
    color: #E53935;
    font-weight: 900;
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border: 1px solid #C7D9E2 !important;
    border-radius: 8px !important;
    color: #263D4A !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #367F91 !important;
    box-shadow: 0 0 0 1px #367F91 !important;
}

.stButton > button {
    background: #367F91;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 22px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #245B78;
    color: white;
    border: none;
}

button[kind="primary"] {
    background: #D16F5E !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    padding: 12px 28px !important;
}

button[kind="primary"]:hover {
    background: #B95749 !important;
    color: white !important;
}

div[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px dashed #8BAFBD;
    border-radius: 10px;
    padding: 12px;
}

.footer {
    text-align: center;
    color: #66808D;
    font-size: 12px;
    padding: 25px 10px;
    margin-top: 35px;
    border-top: 1px solid #D7E4E9;
}
</style>
""", unsafe_allow_html=True)


# ---------- DATABASE CONNECTION ----------
def get_database_connection():

    if "DATABASE_URL" not in st.secrets:
        raise Exception(
            "DATABASE_URL is missing from Streamlit Cloud Secrets"
        )

    database_url = st.secrets["DATABASE_URL"]

    return psycopg.connect(database_url)

# ---------- TIGRIS CONNECTION ----------
def get_tigris_client():

    config = st.secrets["tigris"]

    client = boto3.client(
        "s3",
        endpoint_url=config["endpoint_url"],
        aws_access_key_id=config["access_key_id"],
        aws_secret_access_key=config["secret_access_key"],
        region_name=config["region"],
        config=Config(signature_version="s3v4")
    )

    return client, config["bucket_name"]


# ---------- FILE UPLOAD ----------
def upload_to_tigris(
    client,
    bucket_name,
    uploaded_file,
    submission_id,
    category
):

    original_name = os.path.basename(uploaded_file.name)

    safe_name = re.sub(
        r"[^A-Za-z0-9._-]",
        "_",
        original_name
    )

    file_id = uuid.uuid4()

    storage_path = (
        f"submissions/{submission_id}/"
        f"{category}/{file_id}_{safe_name}"
    )

    file_bytes = uploaded_file.getvalue()

    client.put_object(
        Bucket=bucket_name,
        Key=storage_path,
        Body=file_bytes,
        ContentType=uploaded_file.type or "application/octet-stream"
    )

    return {
        "file_id": file_id,
        "file_name": original_name,
        "file_type": uploaded_file.type or "application/octet-stream",
        "file_size": len(file_bytes),
        "storage_path": storage_path,
        "file_category": category
    }


# ---------- SAVE DATA IN NEON POSTGRESQL ----------
def save_submission_to_database(
    submission_id,
    paper_title,
    research_category,
    abstract,
    keywords,
    research_type,
    research_methodology,
    iks_domain,
    references,
    author_name,
    author_email,
    author_institution,
    author_department,
    author_country,
    author_orcid,
    coauthor_data,
    file_records
):

    with get_database_connection() as conn:

        with conn.cursor() as cursor:

            # Save research submission
            cursor.execute(
                """
                INSERT INTO research_submissions (
                    submission_id,
                    paper_title,
                    research_category,
                    abstract,
                    keywords,
                    research_type,
                    research_methodology,
                    iks_domain,
                    bibliography,
                    status
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )
                """,
                (
                    submission_id,
                    paper_title,
                    research_category,
                    abstract,
                    keywords,
                    research_type,
                    research_methodology,
                    iks_domain,
                    references,
                    "Submitted"
                )
            )

            # Save main author
            cursor.execute(
                """
                INSERT INTO authors (
                    submission_id,
                    author_name,
                    email,
                    institution,
                    department,
                    country,
                    orcid_id,
                    author_role
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    submission_id,
                    author_name,
                    author_email,
                    author_institution,
                    author_department,
                    author_country,
                    author_orcid or None,
                    "Main Author"
                )
            )

            # Save co-authors
            for coauthor in coauthor_data:

                cursor.execute(
                    """
                    INSERT INTO authors (
                        submission_id,
                        author_name,
                        email,
                        institution,
                        department,
                        country,
                        orcid_id,
                        author_role
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        submission_id,
                        coauthor["name"].strip(),
                        coauthor["email"].strip(),
                        coauthor["institution"].strip(),
                        coauthor["department"].strip(),
                        coauthor["country"].strip(),
                        coauthor["orcid"].strip() or None,
                        "Co-author"
                    )
                )

            # Save file metadata
            for file_record in file_records:

                cursor.execute(
                    """
                    INSERT INTO research_files (
                        file_id,
                        submission_id,
                        file_name,
                        file_type,
                        file_size,
                        storage_path,
                        file_category
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        file_record["file_id"],
                        submission_id,
                        file_record["file_name"],
                        file_record["file_type"],
                        file_record["file_size"],
                        file_record["storage_path"],
                        file_record["file_category"]
                    )
                )


# ---------- HELPER FUNCTIONS ----------
def show_label(label, required=False):

    star = '<span class="required-star">*</span>' if required else ''

    st.markdown(
        f'<div class="field-label">{label} {star}</div>',
        unsafe_allow_html=True
    )


def required_text_input(label, key, **kwargs):

    show_label(label, required=True)

    return st.text_input(
        label,
        key=key,
        label_visibility="collapsed",
        **kwargs
    )


def optional_text_input(label, key, **kwargs):

    show_label(label)

    return st.text_input(
        label,
        key=key,
        label_visibility="collapsed",
        **kwargs
    )


def required_text_area(label, key, **kwargs):

    show_label(label, required=True)

    return st.text_area(
        label,
        key=key,
        label_visibility="collapsed",
        **kwargs
    )


# ---------- HEADER ----------
st.markdown("""
<div class="main-header">
    <div class="header-top">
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


# ---------- RESEARCH DETAILS ----------
st.markdown(
    '<div class="section-heading">📘 Research Details</div>',
    unsafe_allow_html=True
)

paper_title = required_text_input(
    "Research Paper Title",
    "paper_title"
)

research_category = required_text_input(
    "Research Category / Subject Area",
    "research_category"
)

abstract = required_text_area(
    "Abstract",
    "abstract",
    height=150
)

keywords = required_text_input(
    "Keywords (3–8, comma-separated)",
    "keywords",
    placeholder="Example: Artificial Intelligence, Education, Sustainability"
)

show_label("Research Type", required=True)

research_type = st.selectbox(
    "Research Type",
    [
        "Select Research Type",
        "Original Research",
        "Review Paper",
        "Case Study",
        "Conceptual Paper",
        "Other"
    ],
    label_visibility="collapsed"
)

research_methodology = required_text_area(
    "Research Methodology",
    "research_methodology",
    height=110
)

iks_domain = required_text_input(
    "Relevant Indian Knowledge System (IKS) Domain",
    "iks_domain"
)


# ---------- MAIN AUTHOR DETAILS ----------
st.markdown(
    '<div class="section-heading">👤 Main Author Details</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    author_name = required_text_input(
        "Full Name",
        "author_name"
    )

    author_email = required_text_input(
        "Email Address",
        "author_email"
    )

    author_institution = required_text_input(
        "Institution / Organization",
        "author_institution"
    )

with col2:

    author_department = required_text_input(
        "Department",
        "author_department"
    )

    author_country = required_text_input(
        "Country",
        "author_country",
        value=""
    )

    author_orcid = optional_text_input(
        "ORCID ID (Optional)",
        "author_orcid"
    )


# ---------- CO-AUTHOR DETAILS ----------
st.markdown(
    '<div class="section-heading">👥 Co-author Details</div>',
    unsafe_allow_html=True
)

st.caption(
    "Add the details of your co-authors. "
    "All fields except ORCID ID are required."
)

button_col1, button_col2 = st.columns(2)

with button_col1:

    if st.button("➕ Add Co-author"):

        if st.session_state.coauthors < 10:
            st.session_state.coauthors += 1
            st.rerun()

        else:
            st.warning("Maximum 10 co-authors can be added.")

with button_col2:

    if st.button("➖ Remove Last Co-author"):

        if st.session_state.coauthors > 0:
            st.session_state.coauthors -= 1
            st.rerun()


coauthor_data = []

for i in range(st.session_state.coauthors):

    st.markdown(f"**Co-author {i + 1}**")

    c1, c2 = st.columns(2)

    with c1:

        c_name = required_text_input(
            "Full Name",
            f"co_name_{i}"
        )

        c_email = required_text_input(
            "Email Address",
            f"co_email_{i}"
        )

        c_institution = required_text_input(
            "Institution / Organization",
            f"co_institution_{i}"
        )

    with c2:

        c_department = required_text_input(
            "Department",
            f"co_department_{i}"
        )

        c_country = required_text_input(
            "Country",
            f"co_country_{i}",
            value=""
        )

        c_orcid = optional_text_input(
            "ORCID ID (Optional)",
            f"co_orcid_{i}"
        )

    coauthor_data.append({
        "name": c_name,
        "email": c_email,
        "institution": c_institution,
        "department": c_department,
        "country": c_country,
        "orcid": c_orcid
    })

    if i < st.session_state.coauthors - 1:
        st.divider()


# ---------- MANUSCRIPT UPLOAD ----------
st.markdown(
    '<div class="section-heading">📄 Manuscript Upload</div>',
    unsafe_allow_html=True
)

show_label("Research Paper Upload (PDF/DOCX)", required=True)

research_paper = st.file_uploader(
    "Research Paper Upload",
    type=["pdf", "docx"],
    label_visibility="collapsed",
    help="Upload PDF or DOCX. Maximum size: 200 MB."
)

show_label("Supplementary Files (Optional)")

supplementary_files = st.file_uploader(
    "Supplementary Files",
    accept_multiple_files=True,
    label_visibility="collapsed"
)

references = required_text_area(
    "References and Bibliography",
    "references",
    height=130,
    placeholder="Enter your references and bibliography here..."
)


# ---------- SUBMISSION ----------
st.markdown(
    '<div class="section-heading">📨 Submit Research Paper</div>',
    unsafe_allow_html=True
)

st.write(
    "Please review all the information before submitting your research paper."
)


if st.button(
    "🚀 Submit Paper",
    type="primary",
    use_container_width=True
):

    errors = []

    # Research validation
    if not paper_title.strip():
        errors.append("Research Paper Title is required.")

    if not research_category.strip():
        errors.append("Research Category is required.")

    if not abstract.strip():
        errors.append("Abstract is required.")

    if not keywords.strip():
        errors.append("Keywords are required.")

    else:

        keyword_list = [
            k.strip() for k in keywords.split(",") if k.strip()
        ]

        if not 3 <= len(keyword_list) <= 8:
            errors.append("Please enter between 3 and 8 keywords.")

    if research_type == "Select Research Type":
        errors.append("Please select a Research Type.")

    if not research_methodology.strip():
        errors.append("Research Methodology is required.")

    if not iks_domain.strip():
        errors.append("Relevant IKS Domain is required.")

    # Main author validation
    if not author_name.strip():
        errors.append("Main Author Name is required.")

    if not author_email.strip():
        errors.append("Main Author Email is required.")

    elif not re.match(
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        author_email
    ):
        errors.append("Please enter a valid Main Author Email.")

    if not author_institution.strip():
        errors.append("Main Author Institution is required.")

    if not author_department.strip():
        errors.append("Main Author Department is required.")

    if not author_country.strip():
        errors.append("Main Author Country is required.")

    # Co-author validation
    for i, coauthor in enumerate(coauthor_data):

        if not coauthor["name"].strip():
            errors.append(f"Co-author {i + 1}: Name is required.")

        if not coauthor["email"].strip():
            errors.append(f"Co-author {i + 1}: Email is required.")

        elif not re.match(
            r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
            coauthor["email"]
        ):
            errors.append(f"Co-author {i + 1}: Invalid email address.")

        if not coauthor["institution"].strip():
            errors.append(f"Co-author {i + 1}: Institution is required.")

        if not coauthor["department"].strip():
            errors.append(f"Co-author {i + 1}: Department is required.")

        if not coauthor["country"].strip():
            errors.append(f"Co-author {i + 1}: Country is required.")

    # File validation
    if research_paper is None:
        errors.append("Please upload your Research Paper.")

    elif research_paper.size > 200 * 1024 * 1024:
        errors.append("Research Paper must not exceed 200 MB.")

    if not references.strip():
        errors.append("References and Bibliography are required.")

    # ---------- VALIDATION RESULT ----------
    if errors:

        st.error("Please correct the following details:")

        for error in errors:
            st.write(f"❌ {error}")

    else:

        try:

            # UUID for PostgreSQL
            submission_id = uuid.uuid4()

            # User-facing submission reference
            display_submission_id = (
                "LS-"
                + datetime.now(timezone.utc).strftime("%Y%m%d")
                + "-"
                + submission_id.hex[:8].upper()
            )

            with st.spinner(
                "Submitting your research paper. Please wait..."
            ):

                # Connect to Tigris
                tigris_client, bucket_name = get_tigris_client()

                # Upload manuscript and supplementary files
                file_records = []

                main_file_record = upload_to_tigris(
                    tigris_client,
                    bucket_name,
                    research_paper,
                    submission_id,
                    "manuscript"
                )

                file_records.append(main_file_record)

                for supplementary_file in supplementary_files:

                    supplementary_record = upload_to_tigris(
                        tigris_client,
                        bucket_name,
                        supplementary_file,
                        submission_id,
                        "supplementary"
                    )

                    file_records.append(supplementary_record)

                # Save all metadata in Neon PostgreSQL
                save_submission_to_database(
                    submission_id,
                    paper_title.strip(),
                    research_category.strip(),
                    abstract.strip(),
                    keywords.strip(),
                    research_type,
                    research_methodology.strip(),
                    iks_domain.strip(),
                    references.strip(),
                    author_name.strip(),
                    author_email.strip(),
                    author_institution.strip(),
                    author_department.strip(),
                    author_country.strip(),
                    author_orcid.strip(),
                    coauthor_data,
                    file_records
                )

            # ---------- SUCCESS CONFIRMATION ----------
            st.success(
                "🎉 Your research paper has been submitted successfully!"
            )

            st.markdown("### 📋 Submission Confirmation")

            st.write("**Submission ID:**", display_submission_id)
            st.write("**Research Paper Title:**", paper_title)
            st.write("**Research Category:**", research_category)
            st.write("**Research Type:**", research_type)
            st.write("**Main Author:**", author_name)
            st.write("**Main Author Email:**", author_email)
            st.write("**Institution:**", author_institution)
            st.write("**Uploaded Manuscript:**", research_paper.name)
            st.write("**Co-authors:**", len(coauthor_data))
            st.write("**Total Files Uploaded:**", len(file_records))

            for i, coauthor in enumerate(coauthor_data):
                st.write(
                    f"**Co-author {i + 1}:** "
                    f"{coauthor['name']} ({coauthor['email']})"
                )

            st.info(
                "Please save your Submission ID for future reference."
            )

        except Exception as e:

            st.error(
                "We could not complete your submission. "
                "Please try again later or contact the administrator."
            )

            # Print detailed error in Streamlit Cloud Logs
            print("SUBMISSION ERROR:", repr(e))
            traceback.print_exc()


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    ✦ LIFE SUTRA ✦
    <br>
    Research • Knowledge • Excellence
    <br><br>
    Where Ideas Create Change.
</div>
""", unsafe_allow_html=True)
