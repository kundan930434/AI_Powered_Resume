import sqlite3
from datetime import datetime


DATABASE_PATH = "database/resume_ai.db"


def create_database():

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS screening_results (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            candidate_name TEXT,

            email TEXT,

            phone TEXT,

            skill_score REAL,

            semantic_score REAL,

            experience_score REAL,

            education_score REAL,

            project_score REAL,

            certification_score REAL,

            final_score REAL,

            matched_skills TEXT,

            missing_skills TEXT,

            created_at TEXT
        )
    """)

    connection.commit()

    connection.close()


def save_candidate(result):

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO screening_results (

            candidate_name,
            email,
            phone,
            skill_score,
            semantic_score,
            experience_score,
            education_score,
            project_score,
            certification_score,
            final_score,
            matched_skills,
            missing_skills,
            created_at

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        result.get("name", ""),

        result.get("email", ""),

        result.get("phone", ""),

        result.get("skill_score", 0),

        result.get("semantic_score", 0),

        result.get("experience_score", 0),

        result.get("education_score", 0),

        result.get("project_score", 0),

        result.get("certification_score", 0),

        result.get("final_score", 0),

        ", ".join(
            result.get("matched_skills", [])
        ),

        ", ".join(
            result.get("missing_skills", [])
        ),

        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    ))

    connection.commit()

    connection.close()