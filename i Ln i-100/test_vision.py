import cv2
import numpy as np
import face_recognition
import os
from PIL import Image

def test_webcam():
    print("Testing webcam...")
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return False
    ret, frame = cap.read()
    cap.release()
    if not ret:
        print("Error: Could not read from webcam")
        return False
    print("Webcam test: Success")
    return True

def test_image(image_path):
    print(f"\nTesting image: {image_path}")
    
    # Test with PIL
    try:
        img = Image.open(image_path)
        print("PIL: Successfully opened image")
        print(f"Image mode: {img.mode}")
        print(f"Image size: {img.size}")
        
        # Convert to RGB if needed
        if img.mode != 'RGB':
            img = img.convert('RGB')
            print("Converted to RGB mode")
    except Exception as e:
        print(f"PIL Error: {str(e)}")
        return False
        
    # Test with face_recognition
    try:
        img_array = np.array(img)
        print("Converted to numpy array")
        faces = face_recognition.face_locations(img_array)
        print(f"Detected faces: {len(faces)}")
        if len(faces) > 0:
            print("Face encoding: Success")
            return True
    except Exception as e:
        print(f"face_recognition Error: {str(e)}")
        return False
    
    return len(faces) > 0

def main():
    # Test webcam
    webcam_ok = test_webcam()
    
    # Test creator image
    image_path = os.path.join("memory", "vision", "faces", "creator_face.jpg")
    image_ok = test_image(image_path)
    
    # Overall status
    print("\nTest Results:")
    print(f"Webcam: {'OK' if webcam_ok else 'FAILED'}")
    print(f"Face Image: {'OK' if image_ok else 'FAILED'}")
    
    if not webcam_ok or not image_ok:
        print("\nTroubleshooting Tips:")
        if not webcam_ok:
            print("- Check if webcam is connected and accessible")
            print("- Try closing other applications using the webcam")
        if not image_ok:
            print("- Ensure creator_face.jpg exists in memory/vision/faces/")
            print("- Image should be a clear frontal face photo")
            print("- Try using a different photo if face detection fails")

if __name__ == "__main__":
    main()