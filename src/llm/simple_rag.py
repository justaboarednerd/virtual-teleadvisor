"""
Simple RAG Implementation for Quick Testing
"""

import json
import os
from sentence_transformers import SentenceTransformer
import requests


class SimpleRAG:
    """Minimal RAG system for testing"""
    
    def __init__(self):
        self.embed_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        self.documents = []
        self.embeddings = None
        
    def load_knowledge_base(self, path="data/knowledge_base/faq_database.json"):
        """Load FAQ database"""
        if not os.path.exists(path):
            print(f"⚠️  Knowledge base not found: {path}")
            return False
            
        with open(path) as f:
            self.documents = json.load(f)
        
        print(f"✅ Loaded {len(self.documents)} documents")
        
        # Generate embeddings
        texts = [doc['text'] for doc in self.documents]
        self.embeddings = self.embed_model.encode(texts)
        
        return True
    
    def retrieve(self, query, top_k=3):
        """Simple semantic search"""
        query_embedding = self.embed_model.encode([query])[0]
        
        # Compute similarities
        from numpy import dot
        from numpy.linalg import norm
        
        scores = []
        for i, doc_emb in enumerate(self.embeddings):
            similarity = dot(query_embedding, doc_emb) / (norm(query_embedding) * norm(doc_emb))
            scores.append((i, similarity))
        
        # Sort by score
        scores.sort(key=lambda x: x[1], reverse=True)
        
        # Get top-k
        results = []
        for idx, score in scores[:top_k]:
            results.append({
                'text': self.documents[idx]['text'],
                'score': float(score),
                'metadata': self.documents[idx]['metadata']
            })
        
        return results
    
    def generate(self, query, context):
        """Generate answer using Ollama"""
        prompt = f"""You are a helpful customer service assistant.
Use the following context to answer the question.

Context:
{context}

Question: {query}

Provide a clear, helpful answer based on the context.

Answer:"""
        
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3.2",
                    "prompt": prompt,
                    "stream": False,
                    "options": {"num_predict": 200, "temperature": 0.7}
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json().get('response', 'Error generating response')
            else:
                return f"Error: HTTP {response.status_code}"
                
        except Exception as e:
            return f"Error connecting to Ollama: {e}"
    
    def answer(self, query):
        """Full RAG pipeline"""
        # Retrieve
        results = self.retrieve(query, top_k=3)
        
        # Build context
        context = "\n\n".join([r['text'] for r in results])
        
        # Generate
        answer = self.generate(query, context)
        
        return {
            'answer': answer,
            'sources': results
        }


if __name__ == "__main__":
    print("Simple RAG Demo")
    print("="*60)
    
    rag = SimpleRAG()
    
    if rag.load_knowledge_base():
        query = "How do I reset my password?"
        print(f"\nQuery: {query}")
        
        result = rag.answer(query)
        
        print(f"\n💬 Answer:\n{result['answer']}")
        print(f"\n📚 Sources:")
        for i, src in enumerate(result['sources'], 1):
            print(f"  {i}. [Score: {src['score']:.3f}] {src['text'][:60]}...")
