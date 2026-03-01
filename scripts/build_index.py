"""
Build FAISS index from knowledge base
"""

import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

print("="*60)
print("INDEX BUILDER")
print("="*60)

# Load knowledge base
kb_path = "data/knowledge_base/faq_database.json"
if not os.path.exists(kb_path):
    print(f"❌ Knowledge base not found: {kb_path}")
    print("   Run: python scripts/generate_knowledge_base.py")
    sys.exit(1)

with open(kb_path) as f:
    documents = json.load(f)

print(f"\n📚 Loaded {len(documents)} documents")

# Build index (simplified for quick start)
print("\n🔨 Building embeddings...")
from sentence_transformers import SentenceTransformer
import faiss
import pickle

model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
texts = [doc['text'] for doc in documents]

embeddings = model.encode(texts, show_progress_bar=True)

# Create FAISS index
print("\n📊 Creating FAISS index...")
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings.astype('float32'))

# Save
os.makedirs("data/processed", exist_ok=True)
faiss.write_index(index, "data/processed/faiss.index")

with open("data/processed/documents.pkl", 'wb') as f:
    pickle.dump(documents, f)

print(f"\n✅ Index built successfully!")
print(f"   - FAISS index: data/processed/faiss.index")
print(f"   - Documents: data/processed/documents.pkl")
print(f"   - Dimension: {dimension}")
print("\n🚀 Ready to run: streamlit run dashboard/app.py")

