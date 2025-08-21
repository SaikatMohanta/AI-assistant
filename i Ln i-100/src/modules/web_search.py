import requests
from bs4 import BeautifulSoup
import json

class WebSearch:
    def __init__(self):
        self.base_url = "https://api.duckduckgo.com/"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def search(self, query, num_results=5):
        try:
            params = {
                'q': query,
                'format': 'json',
                'no_html': 1,
                'skip_disambig': 1
            }
            
            response = requests.get(self.base_url, params=params, headers=self.headers)
            data = response.json()
            
            results = []
            
            # Add main abstract if available
            if data.get('Abstract'):
                results.append(f"Summary: {data['Abstract']}")
            
            # Add related topics
            for i, topic in enumerate(data.get('RelatedTopics', []), start=1):
                if i > num_results:
                    break
                if 'Text' in topic:
                    results.append(f"{i}. {topic['Text']}")
                    if 'FirstURL' in topic:
                        results[-1] += f"\n   URL: {topic['FirstURL']}"
            
            return results if results else ["No search results found. Please try a different query."]
            
        except Exception as e:
            return [f"Search error: {str(e)}"]