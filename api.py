"""
SHL Assessment Recommendation API
Uses semantic similarity over SHL assessment catalog
Exposed via FastAPI (/docs)
"""

from fastapi import FastAPI
from pydantic import BaseModel
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# --------------------
# APP
# --------------------
app = FastAPI(
    title="SHL Assessment Recommendation API",
    description="API to recommend SHL assessments based on job requirements",
    version="1.0"
)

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

# --------------------
# TEXT BUILDER (IDENTICAL TO recommender.py)
# --------------------
def build_text(item):
    title = item.get("assessment_name", "")
    description = item.get("description", "")
    job_family = item.get("job_family", "")
    test_type = item.get("test_type", "")

    return f"{title}. {description}. {job_family}. Test Type: {test_type}".strip()

texts = [build_text(item) for item in assessments]

# --------------------
# MODEL + EMBEDDINGS
# --------------------
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(texts, show_progress_bar=False)

# --------------------
# REQUEST MODEL (USES query – AS PER SHL DOC)
# --------------------
class QueryRequest(BaseModel):
    query: str

# --------------------
# ROUTES
# --------------------
@app.get("/")
def home():
    return {"status": "SHL Recommendation API is running"}

@app.post("/recommend")
def recommend(req: QueryRequest):
    query_embedding = model.encode([req.query])
    scores = cosine_similarity(query_embedding, embeddings)[0]

    top_indices = np.argsort(scores)[::-1][:TOP_K]

    recommendations = []
    for idx in top_indices:
        item = assessments[idx]
        recommendations.append({
            "assessment_name": item.get("assessment_name"),
            "similarity_score": round(float(scores[idx]), 3),
            "url": item.get("url")
        })

    return {
        "query": req.query,
        "recommendations": recommendations
    }
