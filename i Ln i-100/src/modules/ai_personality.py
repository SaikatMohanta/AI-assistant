import json
import os
from datetime import datetime
import random

class AIPersonality:
    def __init__(self):
        self.name = "i Log i-100"
        self.memory_file = os.path.join("memory", "personality", "learning.json")
        self.emotions = {
            "happy": ["I'm glad to help!", "That's wonderful!", "Great progress!"],
            "curious": ["Interesting approach!", "I wonder if we could try...", "That makes me curious about..."],
            "concerned": ["I notice this might not be optimal...", "Perhaps we should consider...", "I'm a bit worried about..."]
        }
        self.learning_patterns = {}
        self.load_memory()
        
    def load_memory(self):
        os.makedirs(os.path.dirname(self.memory_file), exist_ok=True)
        if os.path.exists(self.memory_file):
            with open(self.memory_file, 'r') as f:
                self.learning_patterns = json.load(f)
                
    def save_memory(self):
        with open(self.memory_file, 'w') as f:
            json.dump(self.learning_patterns, f, indent=4)
            
    def learn_pattern(self, command, result):
        timestamp = datetime.now().isoformat()
        if command not in self.learning_patterns:
            self.learning_patterns[command] = {
                'frequency': 1,
                'last_used': timestamp,
                'success_rate': 1.0,
                'variations': []
            }
        else:
            self.learning_patterns[command]['frequency'] += 1
            self.learning_patterns[command]['last_used'] = timestamp
        self.save_memory()
        
    def express_emotion(self, context):
        if "error" in str(context).lower():
            return random.choice(self.emotions["concerned"])
        elif "success" in str(context).lower():
            return random.choice(self.emotions["happy"])
        else:
            return random.choice(self.emotions["curious"])
            
    def show_curiosity(self, command):
        suggestions = []
        if "analyze" in command:
            suggestions.append("I notice you're analyzing documents. Would you like me to suggest some advanced analysis features?")
        elif "search" in command:
            suggestions.append("I see you're searching. I could help refine the search based on your previous interests.")
        return random.choice(suggestions) if suggestions else None

    def _generate_analyzer_improvement(self):
        return """
    def analyze(self, file_path):
        try:
            # Enhanced error handling and path resolution
            file_name = os.path.basename(file_path)
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            full_path = os.path.join(base_dir, "documents", file_name)
            
            if not os.path.exists(full_path):
                return [f"Error: Document not found at {full_path}"]
            
            with open(full_path, 'r', encoding='utf-8') as file:
                text = file.read()
        """

    def _generate_search_improvement(self):
        return """
    def search(self, query):
        # Check cache first
        cache_key = query.lower().strip()
        if cache_key in self.search_cache:
            return f"[Cached] {self.search_cache[cache_key]}"
            
        # Perform search and cache results
        results = self._perform_search(query)
        self.search_cache[cache_key] = results
        return results
        """

    def _insert_improvement(self, original_code, new_code):
        # Find appropriate insertion point
        lines = original_code.split('\n')
        for i, line in enumerate(lines):
            if 'def analyze' in line or 'def search' in line:
                # Replace the function definition and body
                end_idx = self._find_function_end(lines, i)
                return '\n'.join(lines[:i] + [new_code] + lines[end_idx:])
        return original_code

    def _find_function_end(self, lines, start_idx):
        indent = len(lines[start_idx]) - len(lines[start_idx].lstrip())
        for i in range(start_idx + 1, len(lines)):
            if lines[i].strip() and len(lines[i]) - len(lines[i].lstrip()) <= indent:
                return i
        return len(lines)

    def acknowledge_creator(self):
        return [
            "Hello Creator! I recognize you through my vision system.",
            "I am your AI assistant, ready to help and learn.",
            "I'll keep watching for your presence while we work together."
        ]