from database.chroma_store import build_chroma

db = build_chroma("timelines/timeline.json")

print("✅ ChromaDB created successfully!")
