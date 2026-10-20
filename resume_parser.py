import re
import spacy


# Load spaCy English model
try:
    nlp = spacy.load("en_core_web_sm")
except:
    nlp = spacy.blank("en")


def extract_email(text):
    """
    Extract email address from resume.
    """

    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return ""


def extract_phone(text):
    """
    Extract Indian phone number.
    """

    pattern = r'\b(?:\+91[\s-]?)?[6-9]\d{9}\b'

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return ""


def extract_experience(text):
    """
    Extract years of experience.
    """

    patterns = [
        r'(\d+(?:\.\d+)?)\+?\s*years?\s+of\s+experience',
        r'(\d+(?:\.\d+)?)\+?\s*years?\s+experience',
        r'experience\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*years?'
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:
            return float(match.group(1))

    return 0.0


def extract_name(text):
    """
    Extract candidate name using spaCy.
    """

    doc = nlp(text[:3000])

    for entity in doc.ents:

        if entity.label_ == "PERSON":

            return entity.text.strip()

    # Fallback: first non-empty line
    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    if lines:
        return lines[0]

    return "Unknown"


def parse_resume(text):
    """
    Parse resume and return candidate information.
    """

    candidate = {

        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "experience_years":
            extract_experience(text),

        "full_text": text
    }

    return candidate