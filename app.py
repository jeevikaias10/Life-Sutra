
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
    background: linear-gradient(135deg, #F1F7FA, #FFF5F0);
    color: #263D4A;
}

.main-header {
    background: linear-gradient(120deg, #245B78, #367F91, #D77D68);
    padding: 30px 20px;
    border-radius: 18px;
    text-align: center;
    color: white;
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

.header-top {
    font-size: 12px;
    letter-spacing: 3px;
    color: #FFFFFF;
    font-weight: 700;
}

.header-tagline {
    color: #FFF0E8 !important;
    font-size: 14px !important;
    font-weight: 600;
}

.section-title {
    background: linear-gradient(100deg, #DCEBF2, #FBE8E0);
    color: #245B78;
    padding: 13px 18px;
    border-left: 5px solid #D77D68;
    border-radius: 8px;
    font-size: 20px;
    font-weight: bold;
    margin-top: 22px;
    margin-bottom: 15px;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label {
    color: #294E63 !important;
    font-weight: 600 !important;
}

div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background: #FFFFFF !important;
    border: 1px solid #B7CEDB !important;
    border-radius: 8px !important;
    color: #263D4A !important;
}

div[data-testid="stFileUploader"] {
    background: #FCEDE7;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #EBCFC4;
}

.stButton > button {
    background: linear-gradient(100deg, #245B78, #367F91);
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: bold;
    min-height: 42px;
    padding: 9px 22px;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #D16F5E, #E18C72);
    color: white !important;
    border: none;
}

.footer {
    background: linear-gradient(120deg, #245B78, #367F91);
    padding: 22px;
    border-radius: 14px;
    text-align: center;
    margin-top: 35px;
    color: white;
}

.footer p {
    color: #FCEDE7 !important;
    font-size: 13px;
    margin: 5px;
}

.required-star {
    color: #E53935;
    font-weight: 900;
}

hr {
    border-color: #D7E4EA;
}

</style>
""", unsafe_allow_html=True)


# ---------- HELPER FOR REQUIRED LABELS ----------
def required_label(label):
    return f"{label} <span class='required-star'>*</span>"


def required_text_input(label, key, **kwargs):
    st.markdown(
        f"<div style='font-weight:600; color:#294E63; margin-bottom:5px;'>"
        f"{required_label(label)}</div>",
        unsafe_allow_html=True
    )
    return st.text_input(
        label,
        key=key,
        label_visibility="collapsed",
        **kwargs
    )


def required_text_area(label, key, **kwargs):
    st.markdown(
        f"<div style='font-weight:600; color:#294E63; margin-bottom:5px;'>"
        f"{required_label(label)}</div>",
        unsafe_allow_html=True
    )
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

st.markdown("""
<div style="text-align:center; color:#526F80; font-size:15px;">
Welcome to <b>Life Sutra</b>. Submit your research paper using the form below.
</div>
""", unsafe_allow_html=True)


# ---------- SESSION STATE ----------
if "coauthors" not in st.session_state:
    st.session_state.coauthors = 1


# ---------- 1. RESEARCH DETAILS ----------
st.markdown(
    '<div class="section-title">1. Research Details</div>',
    unsafe_allow_html=True
)

research_title = required_text_input(
    "Research Paper Title",
    "research_title"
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
    "Keywords (3–8, separated by commas)",
    "keywords"
)

st.markdown(
    f"<div style='font-weight:600; color:#294E63; margin-bottom:5px;'>"
    f"Research Type <span class='required-star'>*</span></div>",
    unsafe_allow_html=True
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
    ],
    label_visibility="collapsed"
)

methodology = required_text_area(
    "Research Methodology",
    "methodology",
    height=100
)

iks_domain = required_text_input(
    "Relevant Indian Knowledge System (IKS) Domain",
    "iks_domain"
)


# ---------- 2. AUTHOR INFORMATION ----------
st.markdown(
    '<div class="section-title">2. Author Information</div>',
    unsafe_allow_html=True
)

st.markdown("### Main Author Details")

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

author_department = required_text_input(
    "Department",
    "author_department"
)

author_country = required_text_input(
    "Country",
    "author_country",
    value="India"
)

author_orcid = st.text_input(
    "ORCID ID (Optional)",
    key="author_orcid"
)

st.markdown("---")
st.markdown("### Co-author Details")

st.caption(
    "Add multiple co-authors. Each co-author has the same details as the main author."
)


# ---------- ADD CO-AUTHOR ----------
if st.button("＋ Add Co-author", key="add_coauthor"):
    st.session_state.coauthors += 1

coauthor_data = []

for i in range(st.session_state.coauthors):

    with st.container(border=True):

        st.markdown(f"**Co-author {i + 1}**")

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

        c_department = required_text_input(
            "Department",
            f"co_department_{i}"
        )

        c_country = required_text_input(
            "Country",
            f"co_country_{i}",
            value="India"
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

        if st.button(
            "🗑 Delete Co-author",
            key=f"delete_co_{i}"
        ):
            if st.session_state.coauthors > 0:
                st.session_state.coauthors -= 1
            st.rerun()


# ---------- 3. MANUSCRIPT UPLOAD ----------
st.markdown(
    '<div class="section-title">3. Manuscript Upload</div>',
    unsafe_allow_html=True
)

st.markdown(
    f"<div style='font-weight:600; color:#294E63; margin-bottom:5px;'>"
    f"Research Paper Upload (PDF/DOCX) "
    f"<span class='required-star'>*</span></div>",
    unsafe_allow_html=True
)

research_paper = st.file_uploader(
    "Research Paper Upload (PDF/DOCX)",
    type=["pdf", "docx"],
    key="research_paper",
    label_visibility="collapsed"
)

supplementary_files = st.file_uploader(
    "Figures / Tables / Supplementary Files",
    accept_multiple_files=True,
    key="supplementary_files"
)

references = required_text_area(
    "References and Bibliography",
    "references",
    height=130
)


# ---------- SUBMISSION ----------
st.markdown("---")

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

    if not re.match(
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        author_email
    ):
        errors.append("Please enter a valid Author Email Address.")

    if not research_paper:
        errors.append("Please upload your Research Paper.")

    if research_paper and research_paper.size > 200 * 1024 * 1024:
        errors.append("Research Paper must be smaller than 200 MB.")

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
            r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
            coauthor["email"]
        ):
            errors.append(
                f"Enter a valid email for Co-author {i + 1}."
            )

    # SHOW ERRORS
    if errors:

        st.error("Please correct the following errors:")

        for error in errors:
            st.error(error)

    else:

        st.success(
            "Your research submission form has passed validation!"
        )

        st.info(
            "The form is ready. Permanent paper storage and submission "
            "database integration will be configured in the next stage."
        )

        st.markdown(
            '<div class="section-title">Submission Preview</div>',
            unsafe_allow_html=True
        )

        st.markdown("### Research Details")
        st.write("**Title:**", research_title)
        st.write("**Category:**", research_category)
        st.write("**Abstract:**", abstract)
        st.write("**Keywords:**", keywords)
        st.write("**Research Type:**", research_type)
        st.write("**Methodology:**", methodology)
        st.write("**IKS Domain:**", iks_domain)

        st.markdown("### Main Author Details")
        st.write("**Name:**", author_name)
        st.write("**Email:**", author_email)
        st.write("**Institution:**", author_institution)
        st.write("**Department:**", author_department)
        st.write("**Country:**", author_country)
        st.write("**ORCID:**", author_orcid or "Not provided")

        st.markdown("### Co-author Details")

        for i, coauthor in enumerate(coauthor_data):
            st.write(f"**Co-author {i + 1}**")
            st.write("Name:", coauthor["name"])
            st.write("Email:", coauthor["email"])
            st.write("Institution:", coauthor["institution"])
            st.write("Department:", coauthor["department"])
            st.write("Country:", coauthor["country"])
            st.write("ORCID:", coauthor["orcid"] or "Not provided")

        st.markdown("### Uploaded Files")
        st.write("**Research Paper:**", research_paper.name)

        if supplementary_files:
            st.write("**Supplementary Files:**")
            for file in supplementary_files:
                st.write("•", file.name)

        st.markdown("### References and Bibliography")
        st.write(references)


# ---------- FOOTER ----------
st.markdown("---")

st.markdown("""
<div class="footer">
    <h3>✦ LIFE SUTRA ✦</h3>
    <p>Empowering Research | Inspiring Innovation</p>
    <p>© 2026 Life Sutra | Research Submission Portal</p>
</div>
""", unsafe_allow_html=True)
