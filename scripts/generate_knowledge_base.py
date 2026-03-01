"""
Generate Synthetic Customer Service Knowledge Base
"""

import json
import os

def generate_faq():
    """Generate synthetic FAQ data"""
    
    faqs = [
        {"id": "1", "question": "How do I reset my password?", "answer": "Click 'Forgot Password' on login page. Enter your email and you'll receive a reset link within 5 minutes.", "category": "Account"},
        {"id": "2", "question": "What payment methods do you accept?", "answer": "We accept Visa, Mastercard, PayPal, and bank transfers. All transactions are SSL encrypted.", "category": "Billing"},
        {"id": "3", "question": "How long does shipping take?", "answer": "Standard shipping: 3-5 business days. Express: 1-2 business days. International: 7-14 days.", "category": "Shipping"},
        {"id": "4", "question": "Can I return an item?", "answer": "Returns accepted within 30 days with original receipt. Items must be unused and in original packaging.", "category": "Returns"},
        {"id": "5", "question": "How do I contact support?", "answer": "Contact us 24/7 via live chat, email (support@company.com), or phone (1-800-XXX-XXXX Mon-Fri 9AM-6PM).", "category": "Support"},
        {"id": "6", "question": "Do you ship internationally?", "answer": "Yes, we ship to over 150 countries. Shipping costs calculated at checkout based on destination.", "category": "Shipping"},
        {"id": "7", "question": "How do I track my order?", "answer": "You'll receive a tracking number via email once shipped. Track on our website under Orders > Track Shipment.", "category": "Shipping"},
        {"id": "8", "question": "What is your refund policy?", "answer": "Refunds processed within 7-10 business days to original payment method after we receive your return.", "category": "Returns"},
        {"id": "9", "question": "Can I change my email address?", "answer": "Go to Settings > Account > Email. Enter new email and verify via link sent to new address.", "category": "Account"},
        {"id": "10", "question": "Are there any items that can't be returned?", "answer": "Digital products, personalized items, and final sale items cannot be returned. Check product pages for eligibility.", "category": "Returns"},
    ]
    
    documents = []
    for faq in faqs:
        documents.append({
            'id': faq['id'],
            'text': f"Q: {faq['question']}\nA: {faq['answer']}",
            'metadata': {
                'question': faq['question'],
                'answer': faq['answer'],
                'category': faq['category'],
                'type': 'faq'
            },
            'source': 'knowledge_base'
        })
    
    return documents

def main():
    print("="*60)
    print("KNOWLEDGE BASE GENERATOR")
    print("="*60)
    
    print("\n📝 Generating FAQ data...")
    documents = generate_faq()
    
    # Save
    output_path = "data/knowledge_base/faq_database.json"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(documents, f, indent=2)
    
    print(f"✅ Saved {len(documents)} documents to {output_path}")
    
    categories = set(d['metadata']['category'] for d in documents)
    print(f"\n📊 Statistics:")
    print(f"  Documents: {len(documents)}")
    print(f"  Categories: {', '.join(sorted(categories))}")
    
    print("\n✅ Knowledge base ready!")
    print("   Next: python scripts/build_index.py")

if __name__ == "__main__":
    main()
