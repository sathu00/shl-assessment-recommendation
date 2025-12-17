import json

RAW_PATH = "data/assessments_raw.json"
CLEAN_PATH = "data/assessments_clean.json"

def clean_text(text):
    if not text:
        return ""
    return " ".join(text.replace("\n", " ").split())

def main():
    with open(RAW_PATH, "r", encoding="utf-8") as f:
        raw = json.load(f)

    cleaned = []

    for item in raw:
        cleaned.append({
            "name": clean_text(item.get("name")),
            "description": clean_text(item.get("description")),
            "job_levels": item.get("job_levels", []),
            "skills": item.get("skills", []),
            "url": item.get("url")
        })

    with open(CLEAN_PATH, "w", encoding="utf-8") as f:
        json.dump(cleaned, f, indent=2, ensure_ascii=False)

    print(f"✅ Cleaned {len(cleaned)} assessments → saved to {CLEAN_PATH}")

if __name__ == "__main__":
    main()
