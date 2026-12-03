
import re


# --------------------------------------------------
# SKILL DATABASE
# --------------------------------------------------

SKILLS = [

    # Programming
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",

    # Web Development
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Express.js",

    # Database
    "SQL",
    "MySQL",
    "Oracle",
    "MongoDB",

    # Data Analysis
    "Pandas",
    "NumPy",
    "Excel",
    "Power BI",
    "Tableau",

    # Artificial Intelligence and ML
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "AI",
    "NLP",
    "Computer Vision",

    # ML Libraries
    "Scikit-learn",
    "TensorFlow",
    "Keras",
    "PyTorch",

    # NLP Tools
    "spaCy",
    "NLTK",
    "BERT",
    "Transformers",
    "Sentence Transformers",

    # Development Frameworks
    "Flask",
    "Streamlit",
    "FastAPI",
    "REST API",

    # Tools and Cloud
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure"
]


# --------------------------------------------------
# SKILL EXTRACTION
# --------------------------------------------------

def extract_skills(text):
    """
    Extract known skills from job descriptions
    and candidate resumes.
    """

    if not text:
        return []

    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS:

        escaped_skill = re.escape(skill.lower())

        # Special handling for C to avoid matching
        # letters inside unrelated words or C++.
        if skill == "C":
            pattern = r"(?<![a-z0-9+#])c(?![a-z0-9+#])"
        else:
            pattern = (
                r"(?<![a-z0-9])"
                + escaped_skill +
                r"(?![a-z0-9])"
            )

        if re.search(pattern, text_lower):
            found_skills.append(skill)

    return found_skills


# --------------------------------------------------
# SKILL MATCHING SCORE
# --------------------------------------------------

def calculate_skill_score(
    required_skills,
    candidate_skills
):
    """
    Calculate the percentage of required skills
    found in the candidate resume.
    """

    required = {
        skill.lower() for skill in required_skills
    }

    candidate = {
        skill.lower() for skill in candidate_skills
    }

    if not required:
        return 0.0

    matched = required.intersection(candidate)

    score = (
        len(matched) / len(required)
    ) * 100

    return round(score, 2)


# --------------------------------------------------
# MATCHED SKILLS
# --------------------------------------------------

def get_matched_skills(
    required_skills,
    candidate_skills
):
    """
    Return skills found in both the JD
    and candidate resume.
    """

    candidate = {
        skill.lower() for skill in candidate_skills
    }

    return [
        skill for skill in required_skills
        if skill.lower() in candidate
    ]


# --------------------------------------------------
# MISSING SKILLS
# --------------------------------------------------

def get_missing_skills(
    required_skills,
    candidate_skills
):
    """
    Find required skills missing from
    the candidate resume.
    """

    candidate = {
        skill.lower() for skill in candidate_skills
    }

    return [
        skill for skill in required_skills
        if skill.lower() not in candidate
    ]


# --------------------------------------------------
# FINAL WEIGHTED SCORE
# --------------------------------------------------

def calculate_final_score(
    skill_score,
    semantic_score,
    experience_score=0,
    education_score=0,
    project_score=0,
    certification_score=0,
    weights=None
):
    """
    Calculate the weighted candidate matching score.

    All component scores should be between 0 and 100.

    Optional weights should be supplied as percentages.
    """

    if weights is None:

        weights = {
            "skill": 35,
            "semantic": 30,
            "experience": 15,
            "education": 10,
            "project": 5,
            "certification": 5
        }

    scores = {
        "skill": skill_score,
        "semantic": semantic_score,
        "experience": experience_score,
        "education": education_score,
        "project": project_score,
        "certification": certification_score
    }

    total_weight = sum(
        weights.get(key, 0) for key in scores
    )

    if total_weight <= 0:
        return 0.0

    final_score = sum(
        scores[key] * weights.get(key, 0)
        for key in scores
    ) / total_weight

    return round(final_score, 2)
