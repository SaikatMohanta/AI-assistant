import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List
from collections import defaultdict
import numpy as np

class TheoryOfMind:
    def __init__(self, user_db_path: str = "memory/users/"):
        self.user_models = defaultdict(dict)
        self.user_db_path = Path(user_db_path)
        self.user_db_path = Path("c:/Users/SaikatMohanta/Documents/i Log i-100/memory/users/")
        self.load_user_models()

    def load_user_models(self):
        """Load persisted user models from disk"""
        try:
            self.user_db_path.mkdir(exist_ok=True, parents=True)
            for user_file in self.user_db_path.glob("*.json"):
                try:
                    with open(user_file, 'r', encoding='utf-8') as f:
                        user_id = user_file.stem
                        self.user_models[user_id] = json.load(f)
                except json.JSONDecodeError:
                    print(f"Error loading user model: {user_file}")
        except Exception as e:
            print(f"Error creating directory: {e}")

    def update_user_model(self, user_id: str, interaction: Dict):
        """Update mental state model for a user"""
        if not isinstance(interaction, dict):
            interaction = {"query": str(interaction)}
            
        current_model = self.user_models[user_id].get("mental_model", {
            "beliefs": defaultdict(float),
            "knowledge": defaultdict(float),
            "intentions": defaultdict(float),
            "personality_traits": defaultdict(float),
            "interaction_history": []
        })

        # Convert defaultdict to dict for JSON serialization
        current_model = {k: dict(v) if isinstance(v, defaultdict) else v 
                        for k, v in current_model.items()}

        # Update core components
        self._analyze_beliefs(current_model, interaction)
        self._update_knowledge(current_model, interaction)
        self._predict_intent(current_model, interaction)
        
        # Maintain interaction history (limit to last 100 interactions)
        current_model["interaction_history"].append({
            "timestamp": datetime.now().isoformat(),
            **interaction
        })
        current_model["interaction_history"] = current_model["interaction_history"][-100:]
        
        # Save updated model
        self.user_models[user_id]["mental_model"] = current_model
        self._save_user_model(user_id)

    def _analyze_beliefs(self, model: Dict, interaction: Dict):
        """Infer user beliefs through linguistic analysis"""
        text = interaction.get("query", "").lower()
        
        belief_keywords = {
            "think": 0.7,
            "believe": 0.9,
            "feel": 0.6,
            "certain": 0.8,
            "maybe": 0.4,
            "probably": 0.5
        }
        
        for word, weight in belief_keywords.items():
            if word in text:
                context = self._extract_context(text, word)
                if context:
                    model["beliefs"][context] = min(1.0, model["beliefs"].get(context, 0) + weight)

    def _extract_context(self, text: str, keyword: str) -> str:
        """Extract context around belief keyword"""
        try:
            words = text.split()
            keyword_idx = words.index(keyword)
            start = max(0, keyword_idx - 3)
            end = min(len(words), keyword_idx + 4)
            return " ".join(words[start:end])
        except ValueError:
            return ""

    def _update_knowledge(self, model: Dict, interaction: Dict):
        """Track and estimate user knowledge levels"""
        text = interaction.get("query", "").lower()
        topics = self._extract_topics(text)
        complexity = self._estimate_complexity(text)
        
        for topic in topics:
            current_knowledge = model["knowledge"].get(topic, 0)
            model["knowledge"][topic] = min(1.0, current_knowledge + (complexity * 0.1))

    def _extract_topics(self, text: str) -> List[str]:
        """Extract topics from text using basic NLP"""
        # Simple keyword-based topic extraction
        topics = []
        topic_keywords = {
            "programming": ["code", "programming", "python", "java"],
            "science": ["science", "physics", "chemistry"],
            "math": ["math", "calculation", "algebra"]
        }
        
        for topic, keywords in topic_keywords.items():
            if any(keyword in text for keyword in keywords):
                topics.append(topic)
        return topics or ["general"]

    def _estimate_complexity(self, text: str) -> float:
        """Estimate query complexity"""
        # Simple complexity estimation based on length and keywords
        words = text.split()
        complexity_score = len(words) / 20.0  # Normalize by typical query length
        
        complex_indicators = ["how", "why", "explain", "compare", "analyze"]
        complexity_score += sum(0.2 for word in complex_indicators if word in text.lower())
        
        return min(1.0, complexity_score)

    def _predict_intent(self, model: Dict, interaction: Dict):
        """Predict user intent using layered analysis"""
        text = interaction.get("query", "").lower()
        surface_intent = self._classify_intent(text)
        
        # Update intent probabilities with decay
        for intent in list(model["intentions"].keys()):
            model["intentions"][intent] *= 0.9  # Decay factor
        
        model["intentions"][surface_intent] = min(
            1.0, 
            model["intentions"].get(surface_intent, 0) + 0.3
        )

    def _save_user_model(self, user_id: str):
        """Persist user model to disk"""
        try:
            user_file = self.user_db_path / f"{user_id}.json"
            with open(user_file, 'w', encoding='utf-8') as f:
                json.dump(self.user_models[user_id], f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving user model: {e}")

    def _classify_intent(self, text: str) -> str:
        """Classify user intent using rule-based approach"""
        intents = {
            "information_request": ["what", "how", "why", "explain", "tell"],
            "action_request": ["do", "make", "create", "play", "stop", "convert", "extract"],
            "clarification": ["mean", "meant", "referring", "talking about"],
            "social": ["hello", "hi", "hey", "thanks", "thank you"],
            "search": ["search", "find", "look up", "google"],
            "media": ["play", "pause", "stop", "music", "video", "audio"],
            "document": ["read", "analyze", "open", "save"]
        }
        
        text = text.lower()
        for intent, keywords in intents.items():
            if any(keyword in text for keyword in keywords):
                return intent
                
        return "general_query"

    def predict_user_needs(self, user_id: str) -> List[Dict]:
        """Anticipate user needs based on mental model"""
        if user_id not in self.user_models:
            return []
            
        model = self.user_models[user_id].get("mental_model", {})
        if not model:
            return []
            
        predictions = []
        
        # Knowledge-based prediction
        for topic, knowledge_level in model.get("knowledge", {}).items():
            if knowledge_level < 0.5:
                predictions.append({
                    "type": "knowledge_gap",
                    "topic": topic,
                    "confidence": 1 - knowledge_level
                })
        
        # Intent-based prediction
        intentions = model.get("intentions", {})
        if intentions:
            primary_intent = max(intentions.items(), key=lambda x: x[1])[0]
            predictions.append({
                "type": "likely_intent",
                "intent": primary_intent,
                "confidence": intentions[primary_intent]
            })
        
        return predictions