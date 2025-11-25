


# import json
# import os

# # ⚡ Paths
# DATA_PATH = "data/arxiv-metadata-oai-snapshot.json"
# OUTPUT_PATH = "data/processed_papers.json"

# # Ensure output folder exists
# os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# processed_papers = []

# batch_size = 10000  # write to file every 10k papers to save memory
# count = 0

# # Process JSON lines one by one
# with open(DATA_PATH, "r", encoding="utf-8") as f_in, open(OUTPUT_PATH, "w", encoding="utf-8") as f_out:
#     for i, line in enumerate(f_in):
#         paper = json.loads(line)
#         processed_papers.append({
#             "id": paper.get("id"),
#             "title": paper.get("title"),
#             "abstract": paper.get("abstract"),
#             "authors": paper.get("authors"),
#             "categories": paper.get("categories"),
#             "update_date": paper.get("update_date")
#         })

#         count += 1

#         # Write in batches to avoid memory overflow
#         if count % batch_size == 0:
#             json.dump(processed_papers, f_out, indent=2)
#             f_out.write("\n")  # separate batches
#             processed_papers = []

#     # Write any remaining papers
#     if processed_papers:
#         json.dump(processed_papers, f_out, indent=2)

# print(f"Processed {count} papers and saved to {OUTPUT_PATH}")




import json
import os

# ⚡ Paths
DATA_PATH = "data/arxiv-metadata-oai-snapshot.json"  # Your Kaggle dump
OUTPUT_PATH = "data/processed_papers.json"

# Ensure output folder exists
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

processed_papers = []

# Read and process each line
with open(DATA_PATH, "r", encoding="utf-8") as f_in:
    for line in f_in:
        paper = json.loads(line)

        # Optional: filter by category (e.g., cs.AI, cs.CL, cs.LG)
        # if "cs.AI" not in paper.get("categories", ""):
        #     continue

        processed_papers.append({
            "id": paper.get("id"),
            "title": paper.get("title"),
            "abstract": paper.get("abstract"),
            "authors": paper.get("authors"),
            "categories": paper.get("categories"),
            "update_date": paper.get("update_date")
        })

# Save as a single valid JSON array
with open(OUTPUT_PATH, "w", encoding="utf-8") as f_out:
    json.dump(processed_papers, f_out, indent=2)

print(f"✅ Processed {len(processed_papers)} papers and saved to {OUTPUT_PATH}")
