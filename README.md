# 🖐️ AI Virtual Hand Gesture Mouse

An AI-powered virtual mouse system built using Python, OpenCV, and MediaPipe that allows users to control their computer using hand gestures through a webcam.

---

# 🚀 Features

✅ Real-time hand tracking  
✅ Cursor movement using index finger  
✅ Left click gesture  
✅ Right click gesture  
✅ Drag & drop support  
✅ Scroll control using gestures  
✅ Smooth cursor movement  
✅ Air drawing mode  
✅ Gesture-based interaction system  


---
# 🐍 Virtual Environment Setup

It is recommended to run this project inside a Python virtual environment.

## Create Virtual Environment

### Windows

```bash

python -m venv venv

```
# 🛠 Technologies Used

- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy





---

# 🧠 How It Works

The system uses MediaPipe Hands to detect and track hand landmarks in real time through the webcam.

Different finger combinations are used as gestures to perform actions such as:

| Gesture | Action |
|---|---|
| Index Finger Up | Move Mouse |
| Thumb + Index Pinch | Left Click |
| Index + Middle Pinch | Right Click |
| Two Fingers Up | Scroll |
| Draw Gesture | Air Drawing Mode |

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/SaqibNawaz56/AI-Virtual-Hand-Mouse.git