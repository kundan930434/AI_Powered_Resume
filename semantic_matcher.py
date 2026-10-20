from functools import lru_cache

from sentence_transformers import SentenceTransformer

from sklearn.metrics.pairwise import cosine_similarity


@lru_cache(maxsize=1)
def get_model():

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    return model


def calculate_semantic_similarity(
    jd_text,
    resume_text
):

    model = get_model()

    # Convert JD into embedding
    jd_embedding = model.encode(
        [jd_text],
        normalize_embeddings=True
    )

    # Convert resume into embedding
    resume_embedding = model.encode(
        [resume_text],
        normalize_embeddings=True
    )

    # Calculate cosine similarity
    similarity = cosine_similarity(
        jd_embedding,
        resume_embedding
    )[0][0]

    # Convert to percentage
    score = float(similarity * 100)

    return round(score, 2)