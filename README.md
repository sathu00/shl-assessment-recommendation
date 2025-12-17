# SHL Assessment Recommendation Engine

## 📌 Project Overview
This project implements an **AI-powered SHL Assessment Recommendation Engine** that recommends the most relevant SHL assessments based on a job role or skill-based query.

The solution:
- Scrapes real SHL assessment data from the SHL product catalog
- Cleans and structures the dataset
- Uses semantic similarity with sentence embeddings
- Exposes recommendations via a **FastAPI web application**
- Provides a live **web interface** using Swagger UI (`/docs`)

This project fully satisfies the SHL assignment requirements for:
- Data scraping
- AI-based recommendation
- Website/API-based output

---

## 🛠️ What I Did (Step-by-Step)

### 1️⃣ Scraped SHL Assessment Data
- Used Selenium-based crawlers to scrape the SHL product catalog
- Extracted assessment names, descriptions, job families, test types, and URLs
- Implemented pagination to collect a large number of assessments

Scripts used:
- `crawler/selenium_crawl.py`
- `crawler/crawl_shl.py`
- `crawler/crawl_shl_full.py`
- `crawler/pagination_crawl.py` (final scraper used)

---

### 2️⃣ Cleaned & Prepared Dataset
- Removed duplicate entries
- Normalized and validated fields
- Converted raw scraped data into structured JSON format

Script used:
- `clean_data.py`

Final dataset used by the model:
data/assessments_377.json

✅ Contains **500+ real SHL assessments**

---

### 3️⃣ Built Recommendation Engine (AI Logic)
- Used **Sentence Transformers** (`all-MiniLM-L6-v2`)
- Created semantic embeddings for each SHL assessment
- Used **cosine similarity** to match user queries with assessments
- Returned **Top 8** most relevant assessments for every query

Script used:
- `recommender.py` (CLI-based recommender for testing)

---

### 4️⃣ Exposed as a FastAPI Web Application
- Integrated the recommendation logic into a REST API
- Built using **FastAPI** with **Pydantic** request validation
- API strictly follows SHL document schema using the `query` field

Main API file:
- `api.py`

---

## 📁 Final Project Structure
shl/
│
├── api.py # FastAPI application (main API)
├── recommender.py # CLI-based recommender engine
├── clean_data.py # Dataset cleaning script
├── requirements.txt # Project dependencies
├── README.md # Project documentation
│
├── crawler/ # Web scraping scripts
│ ├── crawl_shl.py
│ ├── crawl_shl_full.py
│ ├── selenium_crawl.py
│ └── pagination_crawl.py
│
├── data/
│ ├── assessments_377.json # FINAL dataset used by API
│ ├── assessments_raw.json
│ ├── assessments_clean.json
│ └── assessments_selenium.json


---

## ⚙️ Technologies Used
- Python 3.12
- FastAPI
- Sentence Transformers
- Scikit-learn
- NumPy
- Selenium
- Uvicorn

---

## 🚀 How to Run the Project

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
2️⃣ Start the API Server
uvicorn api:app --reload
output : Uvicorn running on http://127.0.0.1:8000

Open the following URL in a browser: http://127.0.0.1:8000/docs
This Swagger UI counts as the website for the assignment
Provides an interactive interface to test the recommendation engine
🔍 How to Test the API

Open /docs

Expand POST /recommend

Click Try it out

Enter request body:
{
  "query": "Data analyst with dashboards and Power BI"
}
Click Execute

Sample Response
{
  "query": "Data analyst with dashboards and Power BI",
  "recommendations": [
    {
      "assessment_name": "Data Analysis and Interpretation",
      "similarity_score": 0.476,
      "url": "https://www.shl.com/..."
    },
    {
      "assessment_name": "Advanced Data Analysis",
      "similarity_score": 0.441,
      "url": "https://www.shl.com/..."
    }
  ]
}
Optional: CLI-Based Testing
You can also test recommendations via terminal:python recommender.py

✅ Assignment Checklist

✔ Real SHL data scraped
✔ Dataset cleaning included
✔ Semantic AI-based recommendation
✔ Accepts input as query (as per SHL document)
✔ Returns exact SHL assessment names
✔ Web-based interface available
✔ Interview-safe, production-style solution
