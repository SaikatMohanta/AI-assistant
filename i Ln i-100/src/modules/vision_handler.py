import cv2
import numpy as np
import socket
import threading
from datetime import datetime
import os
import face_recognition
import json

class VisionHandler:
    def __init__(self):
        # Load configurations
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            "config",
            "vision_config.json"
        )
        with open(config_path, 'r') as f:
            self.config = json.load(f)
            
        self.creator_face_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            "memory",
            "vision",
            "faces",
            "creator_face.jpg"
        )
        
        # Initialize cameras
        self.esp32_ip = self.config['esp32_cam']['ip']
        self.esp32_port = self.config['esp32_cam']['port']
        self.webcam_index = 0  # Default laptop webcam
        self.active_camera = 'webcam'  # Default to webcam
        
        # Vision processing
        self.is_watching = False
        self.last_seen_user = None
        self.creator_encoding = None
        
        # Initialize face detection
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        if not os.path.exists(cascade_path):
            print("Error: Face detection model not found")
            return
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        
        # Try to load existing face or capture new one
        if not self.load_creator_face():
            print("Would you like to capture a new reference photo? (y/n)")
            if input().lower() == 'y':
                self.capture_creator_face()

    def load_creator_face(self):
        if not os.path.exists(self.creator_face_path):
            return False
            
        try:
            # Simple direct loading with face_recognition
            image = face_recognition.load_image_file(self.creator_face_path)
            
            # Basic checks
            if image is None or image.size == 0:
                raise ValueError("Empty image data")
                
            # Get face locations
            face_locations = face_recognition.face_locations(image)
            if len(face_locations) > 0:
                self.creator_encoding = face_recognition.face_encodings(image, face_locations)[0]
                print("Successfully loaded creator's face!")
                return True
            
            print("No face detected in saved image")
            return False
                
        except Exception as e:
            print(f"Error loading creator's face: {str(e)}")
            print("Try capturing a new photo using the webcam")
            return False

    def start_vision(self):
        self.is_watching = True
        self.vision_thread = threading.Thread(target=self._vision_loop)
        self.vision_thread.daemon = True
        self.vision_thread.start()
        return "Vision system activated using laptop webcam and ESP32-CAM!"
        
    def _vision_loop(self):
        webcam = cv2.VideoCapture(self.webcam_index)
        if not webcam.isOpened():
            print("Error: Could not open webcam")
            return
            
        # Set webcam properties
        webcam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        webcam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        webcam.set(cv2.CAP_PROP_FPS, 30)
            
        try:
            while self.is_watching:
                if self.active_camera == 'webcam':
                    ret, frame = webcam.read()
                    if ret and frame is not None:
                        try:
                            # Ensure frame is in correct format
                            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                            # Resize for better performance
                            frame = cv2.resize(frame, (320, 240))
                            result = self._process_frame(frame, 'webcam')
                            if result:
                                print(result)
                        except Exception as e:
                            print(f"Frame processing error: {str(e)}")
                else:
                    frame = self._get_esp32_frame()
                    if frame is not None:
                        self._process_frame(frame, 'esp32')
                        
                # Add small delay to prevent high CPU usage
                cv2.waitKey(1)
                
        except Exception as e:
            print(f"Vision error: {str(e)}")
        finally:
            webcam.release()

    def _process_frame(self, frame, source):
        try:
            # Ensure frame is numpy array
            if not isinstance(frame, np.ndarray):
                return None
                
            # Ensure 8-bit RGB format
            if frame.dtype != np.uint8:
                frame = (frame * 255).astype(np.uint8)
            
            # Process face detection
            face_locations = face_recognition.face_locations(frame)
            if face_locations:
                face_encodings = face_recognition.face_encodings(frame, face_locations)
                
                for face_encoding in face_encodings:
                    matches = face_recognition.compare_faces([self.creator_encoding], face_encoding)
                    if matches[0]:
                        self.last_seen_user = {
                            'timestamp': datetime.now(),
                            'source': source,
                            'type': 'creator'
                        }
                        return "Creator detected!"
            
            return None
            
        except Exception as e:
            print(f"Error processing frame: {str(e)}")
            return None
        
    def _get_esp32_frame(self):
        try:
            url = f"http://{self.esp32_ip}:{self.esp32_port}/capture"
            # Implementation for ESP32-CAM frame capture
            return None
        except:
            return None
            
    def switch_camera(self):
        self.active_camera = 'esp32' if self.active_camera == 'webcam' else 'webcam'
        return f"Switched to {self.active_camera} camera"

    def capture_creator_face(self):
        webcam = cv2.VideoCapture(self.webcam_index)
        if not webcam.isOpened():
            print("Error: Could not open webcam")
            return False
            
        try:
            print("Press SPACE to capture your photo...")
            while True:
                ret, frame = webcam.read()
                if not ret:
                    continue
                    
                # Show preview
                preview = cv2.flip(frame, 1)  # Mirror image for better user experience
                cv2.imshow('Capture Creator Face (Press SPACE)', preview)
                
                key = cv2.waitKey(1)
                if key == 32:  # SPACE key
                    # Process frame for face detection
                    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    face_locations = face_recognition.face_locations(rgb_frame)
                    
                    if len(face_locations) > 0:
                        # Save as PNG for better quality
                        save_path = self.creator_face_path.replace('.jpg', '.png')
                        cv2.imwrite(save_path, frame, [cv2.IMWRITE_PNG_COMPRESSION, 9])
                        self.creator_face_path = save_path  # Update path to PNG
                        
                        # Update face encoding
                        self.creator_encoding = face_recognition.face_encodings(rgb_frame, face_locations)[0]
                        print("Photo captured successfully!")
                        return True
                    else:
                        print("No face detected. Please try again.")
                        
                elif key == 27:  # ESC key
                    print("Cancelled")
                    break
                    
        finally:
            webcam.release()
            cv2.destroyAllWindows()
        return False