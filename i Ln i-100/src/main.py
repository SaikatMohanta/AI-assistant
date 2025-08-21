import os
import sys
from src.core.assistant import Assistant
from src.core.auth import Authentication

def display_response(response):
    if isinstance(response, list):
        for line in response:
            print(line)
    else:
        print(response)

def main():
    try:
        # Initialize authentication
        auth = Authentication()
        print("Welcome to AI Assistant!")
        
        # Get credentials
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        
        # Authenticate
        success, message = auth.authenticate(username, password)
        if not success:
            print(message)
            return
        
        print(message)
        
        # Initialize assistant
        assistant = Assistant()
        
        # Main command loop
        while True:
            try:
                command = input("\nEnter command (or 'exit' to quit): ").strip()
                if command.lower() == 'exit':
                    break
                
                if command:
                    response = assistant.process_command(command, username)
                    display_response(response)
                        
            except KeyboardInterrupt:
                print("\nUse 'exit' to quit properly")
                continue
                
    except Exception as e:
        print(f"An error occurred: {str(e)}")
    finally:
        try:
            if 'assistant' in locals():
                assistant.cleanup()
        except:
            pass

if __name__ == "__main__":
    main()