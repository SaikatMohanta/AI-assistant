import os
from ..modules.web_search import WebSearch
from ..modules.doc_analyzer import DocumentAnalyzer
from ..modules.ai_personality import AIPersonality
from ..modules.vision_handler import VisionHandler
from datetime import datetime

class Assistant:
    def __init__(self):
        self.web_search = WebSearch()
        self.doc_analyzer = DocumentAnalyzer()
        self.personality = AIPersonality()
        self.vision = VisionHandler()  # Initialize vision handler
        self.command_history = []
        
        # Start vision system on initialization
        try:
            self.vision.start_vision()
            print(self.personality.acknowledge_creator())
        except Exception as e:
            print(f"Vision system initialization warning: {str(e)}")
    
    def process_command(self, command, username):
        try:
            # Track command history
            self.command_history.append({
                'command': command,
                'timestamp': datetime.now().isoformat(),
                'user': username
            })
            
            cmd_parts = command.lower().split()
            
            if not cmd_parts:
                return "Please enter a command."
            
            # Process command as before
            result = self._process_core_command(cmd_parts)
            
            # Learn from interaction
            self.personality.learn_pattern(command, result)
            
            # Add personality
            emotion = self.personality.express_emotion(result)
            curiosity = self.personality.show_curiosity(command)
            
            # Combine responses
            if isinstance(result, list):
                result.append("")
                result.append(emotion)
                if curiosity:
                    result.append(curiosity)
            else:
                result = [result, "", emotion]
                if curiosity:
                    result.append(curiosity)
            
            return result
            
        except Exception as e:
            return [f"Error processing command: {str(e)}", 
                    "", 
                    self.personality.express_emotion("error")]
    
    def _process_core_command(self, cmd_parts):
        if cmd_parts[0] == "search":
            query = " ".join(cmd_parts[1:])
            return self.web_search.search(query)
            
        elif cmd_parts[0] == "analyze":
            if len(cmd_parts) < 2:
                return ["Please specify a document to analyze."]
            document_path = " ".join(cmd_parts[1:])
            return self.doc_analyzer.analyze(document_path)
            
        elif cmd_parts[0] == "vision":
            if len(cmd_parts) > 1 and cmd_parts[1] == "switch":
                return self.vision.switch_camera()
            return self.vision.start_vision()
            
        elif cmd_parts[0] == "exit":
            return "Goodbye! I enjoyed our interaction."
            
        else:
            return "Unknown command. Available commands: search, analyze, vision, exit"

    def cleanup(self):
        # Save learning patterns
        self.personality.save_memory()