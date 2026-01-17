# Eye-Gaze and Blink-Based Human–Computer Interaction System

## Project Overview

This project implements a **camera-based eye-tracking and blink-controlled mouse interface**, designed for **Human–Computer Interaction (HCI)** and **Extended Reality (XR)** environments.

The system enables users to:
- Move the mouse cursor using **eye gaze**
- Perform mouse clicks using **intentional eye blinks**

The solution is built using **MediaPipe Face Mesh**, allowing real-time facial landmark detection without specialized hardware.

---

## Academic & XR Relevance

This project aligns with core concepts in:

- Human–Computer Interaction (HCI)
- Eye Tracking Systems
- Assistive Technologies
- XR Interaction Design
- Computer Vision

It demonstrates how **human visual behavior** can be translated into **machine control signals**, a key requirement in XR and accessibility-focused systems.

---

## Key Features

### 1. Eye-Gaze Based Cursor Control
- Tracks iris landmarks using MediaPipe Face Mesh
- Maps eye movement to screen coordinates
- Enables smooth, real-time cursor motion

---

### 2. Blink-Based Click Detection
- Detects intentional eye blinks using eyelid landmark distance
- Uses **temporal filtering** to differentiate natural blinks from commands
- Executes mouse click only if blink duration is within a valid range

---

### 3. Real-Time Eye Movement Visualization
- Plots eye Y-position dynamically using **Matplotlib**
- Helps analyze eye movement stability and behavior
- Useful for debugging and research analysis

---

### 4. Hands-Free Interaction
- No keyboard or mouse required
- Camera-only solution
- Suitable for accessibility and XR environments

---

## Technical Stack

### Language
- **Python 3.x**

### Libraries Used
- **OpenCV** – Video capture and real-time visualization
- **MediaPipe Face Mesh** – Facial landmark & iris tracking
- **PyAutoGUI** – Cursor movement and mouse click automation
- **Matplotlib** – Real-time eye movement plotting
- **NumPy** – Numerical operations
- **Collections (deque)** – Efficient time-series data handling

---

## Project Structure

```plaintext
Eye-Controlled-Mouse/
├── EyeControlledMouse.py   
├── README.md                
```

## System Workflow

- Webcam captures real-time video feed  
- MediaPipe Face Mesh detects **468+ facial landmarks**  
- Iris landmarks control cursor position  
- Eyelid distance is monitored for blink detection  
- Short-duration blink triggers mouse click  
- Eye movement data is plotted live for analysis  

---

## Blink Detection Logic

- Uses vertical distance between upper and lower eyelids  
- A blink is registered if:
(Eye Top − Eye Bottom) < Threshold
- Click is triggered only if blink duration < **0.5 seconds**
- Currently optimized for Left-eye blink triggers.
- Prevents false positives from natural blinking  

---

## Visualization

- Real-time plot of eye Y-position  
- Helps observe gaze movement trends  
- Supports usability evaluation and experimentation  
<img width="726" height="727" alt="image" src="https://github.com/user-attachments/assets/ad8f3cb4-d791-48aa-8dcf-0cb8cbcf8359" />

---

##  Future Enhancements

- Cursor smoothing with Kalman filtering  
- Multi-monitor gaze calibration  
- Integration with AR/VR headsets  
- Gesture + gaze hybrid interaction  
- Fatigue-aware blink classification  

---

## 👤 Author

**Aliza Memon**  
📧 Email: alizanisar11@gmail.com  
🌐 Portfolio: https://portfolioaliza.netlify.app  
