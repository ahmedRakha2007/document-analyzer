from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)

def semantic_search(query, text):

    paragraphs = text.split("\n")

    paragraphs = [
        p for p in paragraphs
        if len(p.strip()) > 20
    ]

    paragraph_embeddings = model.encode(paragraphs)

    query_embedding = model.encode([query])

    similarities = cosine_similarity(
        query_embedding,
        paragraph_embeddings
    )[0]

    ranked = sorted(
        zip(paragraphs, similarities),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked[:5]