import re
from collections import defaultdict
import math

class SearchEngine:
    def __init__(self):
        self.index = defaultdict(list)
        self.docs = {}
        self.doc_count = 0
    
    def index_file(self, doc_id, content):
        self.docs[doc_id] = content
        words = re.findall(r'\w+', content.lower())
        word_freq = defaultdict(int)
        
        for word in words:
            word_freq[word] += 1
        
        for word, freq in word_freq.items():
            self.index[word].append((doc_id, freq))
        
        self.doc_count += 1
    
    def _tf_idf(self, term_freq, doc_freq):
        tf = 1 + math.log10(term_freq) if term_freq > 0 else 0
        idf = math.log10(self.doc_count / doc_freq) if doc_freq > 0 else 0
        return tf * idf
    
    def search(self, query):
        words = re.findall(r'\w+', query.lower())
        scores = defaultdict(float)
        
        for word in words:
            if word in self.index:
                doc_freq = len(self.index[word])
                for doc_id, term_freq in self.index[word]:
                    scores[doc_id] += self._tf_idf(term_freq, doc_freq)
        
        return sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    def phrase_search(self, phrase):
        phrase_lower = phrase.lower()
        results = []
        for doc_id, content in self.docs.items():
            if phrase_lower in content.lower():
                results.append(doc_id)
        return results

if __name__ == "__main__":
    print("\n=== MINI SEARCH ENGINE ===")
    se = SearchEngine()
    
    # Pre-load some documents
    se.index_file("doc1", "Python is a great programming language")
    se.index_file("doc2", "Java is also a programming language")
    se.index_file("doc3", "Python programming is fun and easy")
    print("Loaded 3 sample documents")
    
    while True:
        print("\n" + "="*40)
        print("1. Add Document")
        print("2. Search")
        print("3. Phrase Search")
        print("4. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            doc_id = input("Enter document ID: ")
            content = input("Enter document content: ")
            se.index_file(doc_id, content)
            print(f"✓ Indexed document '{doc_id}'")
        elif choice == '2':
            query = input("Enter search query: ")
            results = se.search(query)
            if results:
                print("\nSearch Results (ranked by relevance):")
                for doc_id, score in results:
                    print(f"  {doc_id}: {score:.4f}")
            else:
                print("No results found")
        elif choice == '3':
            phrase = input("Enter phrase to search: ")
            results = se.phrase_search(phrase)
            if results:
                print(f"\nDocuments containing '{phrase}': {results}")
            else:
                print("No results found")
        elif choice == '4':
            break
