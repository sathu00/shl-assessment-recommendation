import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# --------------------
# CONFIG
# --------------------
DATA_PATH = "data/assessments_377.json"
TOP_K = 8

# --------------------
# LOAD DATA
# --------------------
with open(DATA_PATH, "r", encoding="utf-8") as f:
    assessments = json.load(f)

print(f"Loaded {len(assessments)} assessments")

# --------------------
# TEXT BUILDER
# --------------------
def build_text(item):
    title = item.get("assessment_name", "")
    description = item.get("description", "")
    job_family = item.get("job_family", "")
    test_type = item.get("test_type", "")

    return f"{title}. {description}. {job_family}. Test Type: {test_type}".strip()

texts = [build_text(item) for item in assessments]

# --------------------
# EMBEDDINGS
# --------------------
print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")
embeddings = model.encode(texts, show_progress_bar=True)

# --------------------
# RECOMMENDER LOOP
# --------------------
print("\n=== SHL Assessment Recommendation Engine ===")
print("Type a job role / skill description (or 'exit')\n")

while True:
    query = input("Enter requirement: ").strip()
    if query.lower() == "exit":
        print("Exiting recommender.")
        break

    query_embedding = model.encode([query])
    scores = cosine_similarity(query_embedding, embeddings)[0]

    top_indices = np.argsort(scores)[::-1][:TOP_K]

    print("\nTop Recommended Assessments:\n")

    for rank, idx in enumerate(top_indices, start=1):
        item = assessments[idx]

        name = item.get("assessment_name", "SHL Assessment")
        url = item.get("url", "N/A")
        score = round(float(scores[idx]), 3)

        print(f"{rank}. {name}")
        print(f"   Similarity Score: {score}")
        print(f"   URL: {url}\n")
