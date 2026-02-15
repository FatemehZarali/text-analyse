# text_analysis_tool.py

from collections import Counter
import string

def clean_text(text):
   
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def analyze_text(text):
    cleaned = clean_text(text)
    words = cleaned.split()
    num_words = len(words)
    num_chars = len(text)
    num_sentences = text.count('.') + text.count('!') + text.count('?')
    
    
    word_counts = Counter(words)
    most_common = word_counts.most_common(5)
    
    print("=== Text Analysis ===")
    print(f"Number of words: {num_words}")
    print(f"Number of characters: {num_chars}")
    print(f"Number of sentences: {num_sentences}")
    print("Most common words:")
    for word, count in most_common:
        print(f"  {word}: {count}")

if __name__ == "__main__":
    sample_text = input("Enter text to analyze:\n")
    analyze_text(sample_text)
