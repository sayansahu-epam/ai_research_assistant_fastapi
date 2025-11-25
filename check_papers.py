import json

# Path to your dataset
PATH = "embeddings/paper_embeddings.json"

# Keywords you want to search for
KEYWORDS = [
    "polymer", "polymers",
    "materials", "material",
    "chemistry",
    "biopolymer",
    "plastic",
    "nanomaterials",
]

print(f"Searching for keywords: {KEYWORDS}\n")

with open(PATH, "r", encoding="utf-8") as f:
    papers = json.load(f)

matches = []

for i, p in enumerate(papers):
    text = (
        (p.get("title") or "") + " " +
        (p.get("abstract") or "") + " " +
        (p.get("chunk_text") or "")
    ).lower()

    if any(k.lower() in text for k in KEYWORDS):
        matches.append((i, p.get("title", "NO TITLE")))

# Results
if not matches:
    print("❌ No polymer/material-related papers found in your dataset.")
else:
    print(f"✅ Found {len(matches)} matching papers:\n")
    for idx, title in matches:
        print(f"[{idx}] {title}")
