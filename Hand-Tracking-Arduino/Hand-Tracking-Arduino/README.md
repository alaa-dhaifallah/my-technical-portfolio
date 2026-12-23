Hand Tracking & Gesture-Controlled LEDs
📌 Project Overview
An experimental computer vision project that uses hand tracking to control LED lights through Arduino.

The system detects hand movements using a camera and processes hand gestures with Python. Based on the detected gestures, commands are sent to an Arduino board to control the LEDs.

⚙️ Technologies Used
• Python
• OpenCV
• MediaPipe
• Arduino UNO
• Arduino IDE
• PySerial

🔄 How It Works
1. The camera captures hand movements in real time.
2. MediaPipe detects and tracks hand landmarks.
3. Python processes the detected hand gestures.
4. Commands are sent to Arduino through serial communication.
5. Arduino controls the LED lights based on the received commands.

📁 Project Files
• camera.py – Hand tracking and gesture detection.
• lights.ino – Arduino code for LED control.
• led-output.mp4 – Video demonstration of the LED output.

🎯 Project Goal
To explore the integration of computer vision, Python programming, and hardware control through an interactive gesture-based system.

👩‍💻 Developer
A Computer Science student exploring software engineering, artificial intelligence, and practical technology projects.
