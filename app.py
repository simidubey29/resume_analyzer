import streamlit as st
from utils.file_parser import parse_resume
from utils.analyzer import analyze

st.set_page_config(page_title="Resume Evolution Analyzer")

st.title("📄 Resume Evolution Analyzer")

old_file = st.file_uploader(
    "Upload Old Resume",
    type=["pdf", "json", "png", "jpg", "jpeg"]
)

new_file = st.file_uploader(
    "Upload New Resume",
    type=["pdf", "json", "png", "jpg", "jpeg"]
)

if old_file and new_file:
    resume_old = parse_resume(old_file)
    resume_new = parse_resume(new_file)

    result = analyze(resume_old, resume_new)

    st.subheader("📈 Improvement Score")
    st.metric("Score", result["improvement_score"])

    st.subheader("🧠 Missing Skills")
    st.write(result["missing_skills"])
