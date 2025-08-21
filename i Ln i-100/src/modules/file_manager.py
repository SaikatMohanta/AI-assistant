import os
from pathlib import Path

class FileManager:
    def __init__(self):
        self.allowed_dirs = [
            os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
            os.path.expanduser("~/Documents"),
            os.path.expanduser("~/Downloads")
        ]
        self.restricted_dirs = [
            "/System",
            "/Windows",
            "C:/Windows",
            "C:/Program Files",
            "C:/Program Files (x86)"
        ]
    
    def is_path_allowed(self, path):
        path = os.path.abspath(path)
        for restricted in self.restricted_dirs:
            if path.startswith(restricted):
                return False
        return any(path.startswith(allowed) for allowed in self.allowed_dirs)
    
    def read_file(self, path):
        if not self.is_path_allowed(path):
            raise PermissionError("Access to this directory is restricted")
        
        with open(path, 'r') as file:
            return file.read()
    
    def write_file(self, path, content):
        if not self.is_path_allowed(path):
            raise PermissionError("Access to this directory is restricted")
        
        with open(path, 'w') as file:
            file.write(content)