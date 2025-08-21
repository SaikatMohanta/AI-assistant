import speech_recognition as sr
import pyttsx3
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import numpy as np

class VoiceIO:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 1.0)
        
        # Download required NLTK data
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
            nltk.download('stopwords')
        
        self.stop_words = set(stopwords.words('english'))
        
    def listen(self):
        with sr.Microphone() as source:
            print("Listening... (speak now or wait 5 seconds to cancel)")
            self.recognizer.adjust_for_ambient_noise(source)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                print("Processing audio...")
                text = self.recognizer.recognize_google(audio)
                processed_text = self._process_text(text)
                print(f"You said: {text}")
                return processed_text
            except sr.WaitTimeoutError:
                return "No speech detected"
            except sr.UnknownValueError:
                return "Could not understand audio"
            except sr.RequestError:
                return "Could not request results"
    
    def _process_text(self, text):
        # Tokenize and remove stop words
        tokens = word_tokenize(text.lower())
        filtered_tokens = [w for w in tokens if w not in self.stop_words]
        return " ".join(filtered_tokens)
    
    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()