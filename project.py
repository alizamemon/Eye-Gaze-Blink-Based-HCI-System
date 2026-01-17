import cv2
import mediapipe as mp
import pyautogui
import matplotlib.pyplot as plt
import numpy as np
import time
from collections import deque

# Initialize cameraqqqqqq
cam = cv2.VideoCapture(0)

# Initialize FaceMesh with refined landmarks
face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)

# Get screen size
screen_w, screen_h = pyautogui.size()

# Blink detection variables
blink_detected = False
blink_start_time = 0

# Data for plotting
x_data = deque(maxlen=100)
y_data = deque(maxlen=100)

# Initialize plot
plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], 'g-')

ax.set_xlim(0, 100)
ax.set_ylim(0, screen_h)
ax.set_xlabel('Frame')
ax.set_ylabel('Eye Y-Position')

# Start time for plotting
start_time = time.time()

while True:
    ret, frame = cam.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    output = face_mesh.process(rgb_frame)
    landmark_points = output.multi_face_landmarks
    
    frame_h, frame_w, _ = frame.shape
    
    if landmark_points:
        landmarks = landmark_points[0].landmark
        
        for id, landmark in enumerate(landmarks[474:478]):
            x = int(landmark.x * frame_w)
            y = int(landmark.y * frame_h)
            cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)
            
            if id == 1:
                screen_x = int(landmark.x * screen_w)
                screen_y = int(landmark.y * screen_h)
                pyautogui.moveTo(screen_x, screen_y)
                
                x_data.append(time.time() - start_time)
                y_data.append(frame_h - y)
        
        left_eye_top = landmarks[145].y
        left_eye_bottom = landmarks[159].y
        
        if (left_eye_top - left_eye_bottom) < 0.004:
            if not blink_detected:
                blink_detected = True
                blink_start_time = time.time()
        else:
            if blink_detected:
                blink_duration = time.time() - blink_start_time
                if blink_duration < 0.5:  
                    pyautogui.click()
                blink_detected = False
        
        for landmark in [landmarks[145], landmarks[159]]:
            x = int(landmark.x * frame_w)
            y = int(landmark.y * frame_h)
            cv2.circle(frame, (x, y), 3, (0, 255, 255), -1)
    
    line.set_xdata(np.arange(len(y_data)))
    line.set_ydata(y_data)
    ax.relim()
    ax.autoscale_view()
    plt.draw()
    plt.pause(0.001)
    
    cv2.imshow('Eye Controlled Mouse', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
plt.ioff()
plt.show()
