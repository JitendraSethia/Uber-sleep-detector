import cv2
import pygame
import time
import numpy as np
from scipy.spatial import distance
import os

# Initialize pygame for sound
pygame.mixer.init()

# Eye Aspect Ratio threshold and consecutive frames
EYE_AR_THRESH = 0.21
EYE_AR_CONSEC_FRAMES = 60  # About 2 seconds at 30fps
MIN_EYES_FOR_OPEN = 2  # Need to detect at least 2 eyes to consider them open

# Load alarm sound
alarm_sound = None
if os.path.exists("audio.mp3"):
    alarm_sound = pygame.mixer.Sound("audio.mp3")
    alarm_sound.set_volume(1.0)

def eye_aspect_ratio(eye):
    """Calculate eye aspect ratio"""
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    ear = (A + B) / (2.0 * C)
    return ear

# Load Haar Cascade for face and eye detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# Initialize video capture
cap = cv2.VideoCapture(0)
counter = 0
alarm_playing = False

print("=" * 50)
print("DROWSINESS DETECTOR STARTED")
print("=" * 50)
print("Press 'q' to quit")
print("Keep your face visible to the camera")
print()

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    eyes_detected = False
    face_detected = False
    
    for (x, y, w, h) in faces:
        face_detected = True
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 8, minSize=(20, 20))
        
        if len(eyes) >= MIN_EYES_FOR_OPEN:
            eyes_detected = True
            for (ex, ey, ew, eh) in eyes[:2]:  # Only draw first 2 eyes
                cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
    
    # Only process if face is detected
    if not face_detected:
        # No face detected - reset counter and stop alarm
        counter = 0
        cv2.putText(frame, "No face detected", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        
        if alarm_playing and alarm_sound:
            alarm_sound.stop()
            alarm_playing = False
            print("Alarm stopped - no face detected")
    
    elif eyes_detected:
        # Face detected and eyes are open
        counter = 0
        cv2.putText(frame, "Eyes: OPEN", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Stop alarm immediately when eyes are open
        if alarm_playing and alarm_sound:
            alarm_sound.stop()
            alarm_playing = False
            print("Alarm stopped - eyes open")
    
    else:
        # Face detected but eyes are closed
        counter += 1
        cv2.putText(frame, "Eyes: CLOSED", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
        
        if counter >= EYE_AR_CONSEC_FRAMES:
            cv2.putText(frame, "!!! DROWSINESS ALERT !!!", (10, 70),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 3)
            
            # Start playing alarm if not already playing
            if not alarm_playing and alarm_sound:
                alarm_sound.play(loops=-1)  # Loop indefinitely
                alarm_playing = True
                print("Alarm started - drowsiness detected")
    
    # Display counter
    cv2.putText(frame, f"Closed frames: {counter}/{EYE_AR_CONSEC_FRAMES}", (10, frame.shape[0] - 10),
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    cv2.imshow("Drowsiness Detector - Press 'q' to quit", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Stop alarm before exiting
if alarm_playing and alarm_sound:
    alarm_sound.stop()

cap.release()
cv2.destroyAllWindows()
pygame.quit()
print("\nDetector stopped.")
