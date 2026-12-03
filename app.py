
import streamlit as st
import pandas as pd

from jd_parser import extract_text_from_upload
from resume_parser import parse_resume

from candidate_scorer import (
    extract_skills,
    calculate_skill_score,
    get_missing_skills
)

from semantic_matcher import calculate_similarity

from db_manager import (
    create_database,
    save_candidate
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Shortlisting",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

create_database()


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🤖 AI-Powered Resume Shortlisting System")

st.write(
    "NLP + Semantic Similarity Based "
    "Candidate Ranking System"
)


# --------------------------------------------------
# SIDEBAR - SCORING WEIGHTS
# --------------------------------------------------

st.sidebar.header("Scoring Weights")

skill_weight = st.sidebar.slider(
    "Skill Match", 0, 100, 35
)

semantic_weight = st.sidebar.slider(
    "Semantic Match", 0, 100, 30
)

experience_weight = st.sidebar.slider(
    "Experience", 0, 100, 15
)

education_weight = st.sidebar.slider(
    "Education", 0, 100, 10
)

project_weight = st.sidebar.slider(
    "Projects", 0, 100, 5
)

certification_weight = st.sidebar.slider(
    "Certifications", 0, 100, 5
)


# --------------------------------------------------
# JOB DESCRIPTION
# --------------------------------------------------

st.header("1. Job Description")

jd_file = st.file_uploader(
    "Upload Job Description",
    type=["pdf", "docx", "txt"]
)

jd_text = ""

if jd_file:
    jd_text = extract_text_from_upload(jd_file)

    if jd_text.strip():
        st.success("Job Description loaded successfully.")

        with st.expander("View Job Description"):
            st.write(jd_text)
    else:
        st.error("Could not extract text from Job Description.")

else:
    jd_text = st.text_area(
        "Or paste Job Description here",
        height=200
    )


# --------------------------------------------------
# RESUME UPLOAD
# --------------------------------------------------

st.header("2. Upload Resumes")

resume_files = st.file_uploader(
    "Upload one or multiple resumes",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)


# --------------------------------------------------
# PROCESS BUTTON
# --------------------------------------------------

process_button = st.button("🚀 Analyze Candidates")


if process_button:

    if not jd_text.strip():
        st.error("Please provide a Job Description.")
        st.stop()

    if not resume_files:
        st.error("Please upload at least one resume.")
        st.stop()

    # Extract required skills
    required_skills = extract_skills(jd_text)

    st.info(
        f"Required Skills: {', '.join(required_skills)}"
    )

    results = []

    # --------------------------------------------------
    # PROCESS EACH RESUME
    # --------------------------------------------------

    for resume_file in resume_files:

        try:
            resume_text = extract_text_from_upload(resume_file)

            if not resume_text.strip():
                st.warning(
                    f"Could not extract text from {resume_file.name}"
                )
                continue

            candidate = parse_resume(resume_text)

            candidate_skills = extract_skills(resume_text)

            # Skill score
            skill_score = calculate_skill_score(
                required_skills,
                candidate_skills
            )

            # Semantic score
            semantic_score = calculate_similarity(
                jd_text,
                resume_text
            )

            # Missing skills
            missing_skills = get_missing_skills(
                required_skills,
                candidate_skills
            )

            # Matched required skills
            candidate_skill_set = {
                skill.lower() for skill in candidate_skills
            }

            matched_skills = [
                skill for skill in required_skills
                if skill.lower() in candidate_skill_set
            ]

            # Initial scores
            # These need proper scoring functions before use.
            experience_score = 0
            education_score = 0
            project_score = 0
            certification_score = 0

            # --------------------------------------------------
            # FINAL WEIGHTED SCORE
            # --------------------------------------------------

            total_weight = (
                skill_weight +
                semantic_weight +
                experience_weight +
                education_weight +
                project_weight +
                certification_weight
            )

            if total_weight > 0:

                final_score = (
                    skill_weight * skill_score +
                    semantic_weight * semantic_score +
                    experience_weight * experience_score +
                    education_weight * education_score +
                    project_weight * project_score +
                    certification_weight * certification_score
                ) / total_weight

            else:
                final_score = 0

            final_score = round(final_score, 2)

            # --------------------------------------------------
            # CANDIDATE RESULT
            # --------------------------------------------------

            result = {
                "name": candidate.get("name", "Unknown"),
                "email": candidate.get("email", "Not Found"),
                "phone": candidate.get("phone", "Not Found"),

                "skill_score": skill_score,
                "semantic_score": semantic_score,

                "experience_score": experience_score,
                "education_score": education_score,
                "project_score": project_score,
                "certification_score": certification_score,

                "final_score": final_score,

                "matched_skills": matched_skills,
                "missing_skills": missing_skills
            }

            results.append(result)

            # Save candidate to database
            save_candidate(result)

        except Exception as e:
            st.error(
                f"Error processing {resume_file.name}: {e}"
            )

    # --------------------------------------------------
    # RANK CANDIDATES
    # --------------------------------------------------

    if not results:
        st.error("No resumes could be processed successfully.")
        st.stop()

    results = sorted(
        results,
        key=lambda x: x["final_score"],
        reverse=True
    )

    # --------------------------------------------------
    # RESULTS TABLE
    # --------------------------------------------------

    st.header("3. Candidate Ranking")

    ranking_data = []

    for rank, result in enumerate(results, start=1):

        ranking_data.append({
            "Rank": rank,
            "Candidate": result["name"],
            "Email": result["email"],
            "Skill Match": result["skill_score"],
            "Semantic Match": result["semantic_score"],
            "Final Score": result["final_score"]
        })

    dataframe = pd.DataFrame(ranking_data)

    st.dataframe(
        dataframe,
        use_container_width=True
    )

    # CSV download
    csv_data = dataframe.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Candidate Ranking CSV",
        data=csv_data,
        file_name="candidate_ranking.csv",
        mime="text/csv"
    )

    # --------------------------------------------------
    # CANDIDATE DETAILS
    # --------------------------------------------------

    st.header("4. Candidate Details")

    for result in results:

        with st.expander(
            f"{result['name']} — {result['final_score']}%"
        ):

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Email:**", result["email"])
                st.write("**Phone:**", result["phone"])

                st.write(
                    "**Skill Score:**",
                    f"{result['skill_score']}%"
                )

            with col2:
                st.write(
                    "**Semantic Score:**",
                    f"{result['semantic_score']}%"
                )

                st.write(
                    "**Final Match Score:**",
                    f"{result['final_score']}%"
                )

            st.write("**Matched Required Skills:**")

            st.write(
                ", ".join(result["matched_skills"])
                if result["matched_skills"]
                else "No matched skills detected."
            )

            st.write("**Missing Required Skills:**")

            if result["missing_skills"]:
                st.write(", ".join(result["missing_skills"]))
            else:
                st.success("No missing skills detected.")

            st.write("**Component Scores:**")

            st.write({
                "Experience": result["experience_score"],
                "Education": result["education_score"],
                "Projects": result["project_score"],
                "Certifications": result["certification_score"]
            })

    st.success("Resume analysis completed successfully.")

    st.info(
        "The score represents job-relevance matching "
        "and should be used as decision-support information, "
        "not as an automatic hiring decision."
    )
