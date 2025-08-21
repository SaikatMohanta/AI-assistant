import hashlib
import json
import os
from datetime import datetime, timedelta

class Authentication:
    def __init__(self):
        self.users = {
            "admin": {
                "password": "240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9",  # admin123 hashed
                "name": "Administrator"
            }
        }
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def authenticate(self, username, password):
        if username in self.users:
            if self.users[username]["password"] == self.hash_password(password):
                return True, f"Welcome {self.users[username]['name']}!"
        return False, "Invalid credentials!"
    
    def authenticate(self, username, password):
        if username not in self.users:
            # New user registration
            hashed_pass = self.hash_password(password)
            self.users[username] = {
                'password': hashed_pass,
                'created_at': datetime.now().isoformat()
            }
            self.save_users()
            return True, "New user registered successfully!"
        
        # Existing user authentication
        if self.users[username]['password'] == self.hash_password(password):
            return True, "Authentication successful!"
        return False, "Invalid password!"