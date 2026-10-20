SKILLS = [

    # Programming
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",

    # Web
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

    # Data
    "Pandas",
    "NumPy",
    "Excel",
    "Power BI",
    "Tableau",

    # Machine Learning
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

    # NLP
    "spaCy",
    "NLTK",
    "BERT",
    "Transformers",
    "Sentence Transformers",

    # Development
    "Flask",
    "Streamlit",
    "FastAPI",
    "REST API",

    # Tools
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure"
]


def extract_skills(text):
    """
    Find known skills inside text.
    """

    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return list(set(found_skills))


def calculate_skill_score(
    required_skills,
    candidate_skills
):
    """
    Calculate percentage of required
    skills found in candidate resume.
    """

    if not required_skills:
        return 0.0

    matched = set(
        skill.lower()
        for skill in required_skills
    ).intersection(
        set(
            skill.lower()
            for skill in candidate_skills
        )
    )

    score = (
        len(matched) /
        len(required_skills)
    ) * 100

    return round(score, 2)


def get_missing_skills(
    required_skills,
    candidate_skills
):
    """
    Find required skills missing
    from candidate resume.
    """

    candidate_set = set(
        skill.lower()
        for skill in candidate_skills
    )

    missing = []

    for skill in required_skills:

        if skill.lower() not in candidate_set:

            missing.append(skill)

    return missing
SKILLS = [

    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",

    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Express.js",

    "SQL",
    "MySQL",
    "Oracle",
    "MongoDB",

    "Pandas",
    "NumPy",
    "Excel",
    "Power BI",
    "Tableau",

    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "AI",
    "NLP",
    "Computer Vision",

    "Scikit-learn",
    "TensorFlow",
    "Keras",
    "PyTorch",

    "spaCy",
    "NLTK",
    "BERT",
    "Transformers",
    "Sentence Transformers",

    "Flask",
    "Streamlit",
    "FastAPI",
    "REST API",

    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure"
]


def extract_skills(text):

    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return list(set(found_skills))


def calculate_skill_score(
    required_skills,
    candidate_skills
):

    if not required_skills:

        return 0.0

    required = set(
        skill.lower()
        for skill in required_skills
    )

    candidate = set(
        skill.lower()
        for skill in candidate_skills
    )

    matched = required.intersection(candidate)

    score = (
        len(matched) /
        len(required)
    ) * 100

    return round(score, 2)


def get_missing_skills(
    required_skills,
    candidate_skills
):

    candidate = set(
        skill.lower()
        for skill in candidate_skills
    )

    missing = []

    for skill in required_skills:

        if skill.lower() not in candidate:

            missing.append(skill)

    return missing


def calculate_final_score(
    skill_score,
    semantic_score,
    experience_score=0,
    education_score=0,
    project_score=0,
    certification_score=0
):

    final_score = (

        0.35 * skill_score +

        0.30 * semantic_score +

        0.15 * experience_score +

        0.10 * education_score +

        0.05 * project_score +

        0.05 * certification_score
    )

    return round(final_score, 2)