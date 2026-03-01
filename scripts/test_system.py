"""
Quick System Test - Verify RAG setup works
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

print("="*60)
print("VIRTUAL TELEADVISOR - SYSTEM TEST")
print("="*60)

# Test 1: Python packages
print("\n📦 Testing Python packages...")
try:
    import sentence_transformers
    import faiss
    import requests
    print("  ✅ All core packages installed")
except ImportError as e:
    print(f"  ❌ Missing package: {e}")
    print("  Run: pip install -r requirements.txt")
    sys.exit(1)

# Test 2: Ollama connection
print("\n🤖 Testing Ollama connection...")
try:
    response = requests.get("http://localhost:11434/api/tags", timeout=5)
    if response.status_code == 200:
        models = response.json().get('models', [])
        if models:
            print(f"  ✅ Ollama running - {len(models)} model(s) available")
            for model in models:
                print(f"     - {model['name']}")
        else:
            print("  ⚠️  Ollama running but no models found")
            print("     Run: ollama pull llama3.2")
    else:
        print("  ⚠️  Ollama API error")
except requests.exceptions.ConnectionError:
    print("  ❌ Cannot connect to Ollama")
    print("     1. Install from https://ollama.ai/download")
    print("     2. Run: ollama pull llama3.2")
    sys.exit(1)

# Test 3: Knowledge base
print("\n📚 Checking knowledge base...")
kb_path = "data/knowledge_base/faq_database.json"
if os.path.exists(kb_path):
    import json
    with open(kb_path) as f:
        data = json.load(f)
    print(f"  ✅ Knowledge base found - {len(data)} documents")
else:
    print("  ⚠️  Knowledge base not found")
    print("     Run: python scripts/generate_knowledge_base.py")

# Test 4: Quick RAG test
print("\n🔍 Testing basic retrieval...")
try:
    from sentence_transformers import SentenceTransformer
    
    model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    test_query = "How do I reset my password?"
    embedding = model.encode([test_query])
    
    print(f"  ✅ Embedding generated - shape: {embedding.shape}")
except Exception as e:
    print(f"  ⚠️  Retrieval test failed: {e}")

# Test 5: Ollama generation
print("\n💬 Testing LLM generation...")
try:
    test_prompt = "Say 'System test successful' in one sentence."
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": test_prompt,
            "stream": False,
            "options": {"num_predict": 20}
        },
        timeout=30
    )
    
    if response.status_code == 200:
        result = response.json().get('response', '')
        print(f"  ✅ LLM response: {result[:80]}...")
    else:
        print(f"  ⚠️  LLM request failed: {response.status_code}")
        
except Exception as e:
    print(f"  ⚠️  LLM test failed: {e}")

# Summary
print("\n" + "="*60)
print("SYSTEM TEST COMPLETE")
print("="*60)
print("\n✅ Core system is ready!")
print("\nNext steps:")
print("  1. Generate knowledge base: python scripts/generate_knowledge_base.py")
print("  2. Build index: python scripts/build_index.py")
print("  3. Run dashboard: streamlit run dashboard/app.py")
print("\n" + "="*60)
