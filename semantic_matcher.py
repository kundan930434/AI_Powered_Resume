
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

import streamlit as st


@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


def calculate_similarity(jd_text, resume_text):

    if not jd_text or not resume_text:
        return 0.0

    model = load_model()

    embeddings = model.encode(
        [jd_text, resume_text]
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return round(float(similarity) * 100, 2)


# Compatibility alias
calculate_semantic_similarity = calculate_similarity
