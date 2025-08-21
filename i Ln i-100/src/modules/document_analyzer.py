import PyPDF2
from docx import Document
import os

class DocumentAnalyzer:
    def __init__(self):
        self.supported_formats = {
            '.pdf': self._analyze_pdf,
            '.docx': self._analyze_docx,
            '.txt': self._analyze_text
        }
    
    def analyze_document(self, file_path):
        _, ext = os.path.splitext(file_path)
        if ext not in self.supported_formats:
            raise ValueError(f"Unsupported file format: {ext}")
        
        return self.supported_formats[ext](file_path)
    
    def _analyze_pdf(self, file_path):
        text = ""
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text()
        return self._process_content(text)
    
    def _analyze_docx(self, file_path):
        doc = Document(file_path)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return self._process_content(text)
    
    def _analyze_text(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
        return self._process_content(text)
    
    def _process_content(self, text):
        return {
            'content': text,
            'word_count': len(text.split()),
            'char_count': len(text),
            'summary': text[:200] + "..." if len(text) > 200 else text
        }