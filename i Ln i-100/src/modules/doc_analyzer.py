import os
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.probability import FreqDist
import nltk

class DocumentAnalyzer:
    def __init__(self):
        # Download required NLTK data
        try:
            nltk.data.find('tokenizers/punkt')
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('punkt')
            nltk.download('stopwords')
        
        self.stop_words = set(stopwords.words('english'))
    
    def analyze(self, file_path):
        try:
            # Ensure file_path is a string
            if not isinstance(file_path, str):
                return ["Error: Invalid file path"]
                
            # Get absolute path
            if os.path.isabs(file_path):
                full_path = file_path
            else:
                base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
                full_path = os.path.join(base_dir, "documents", file_path)
                
            # Verify file exists
            if not os.path.exists(full_path):
                return [f"Error: Document not found at {full_path}"]
                
            # Read and analyze file
            with open(full_path, 'r', encoding='utf-8') as file:
                text = file.read()
                
            sentences = sent_tokenize(text)
            words = word_tokenize(text)
            words_no_stop = [word.lower() for word in words if word.isalnum() and word.lower() not in self.stop_words]
            freq_dist = FreqDist(words_no_stop)
            
            return [
                f"Document: {os.path.basename(full_path)}",
                f"Total sentences: {len(sentences)}",
                f"Total words: {len(words)}",
                f"Unique words: {len(set(words_no_stop))}",
                "\nMost common words:",
                *[f"- {word}: {count} times" for word, count in freq_dist.most_common(5)]
            ]
            
        except Exception as e:
            return [f"Error analyzing document: {str(e)}. Path: {file_path}"]