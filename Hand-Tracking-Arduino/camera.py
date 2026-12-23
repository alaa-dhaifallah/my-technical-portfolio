import cv2
import mediapipe as mp
import time
import serial

arduino = serial.Serial('COM4', 9600)
time.sleep(2)

vision = mp.tasks.vision

options = vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1
)

camera = cv2.VideoCapture(0)
start = time.time()

tracker = vision.HandLandmarker.create_from_options(options)

last_command = None

while True:
    success, frame = camera.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    timestamp = int((time.time() - start) * 1000)
    result = tracker.detect_for_video(image, timestamp)

    command = '0'

    if result.hand_landmarks:
        hand = result.hand_landmarks[0]

        count = 0
        fingers = [(8, 6), (12, 10), (16, 14), (20, 18)]

        for tip, joint in fingers:
            if hand[tip].y < hand[joint].y:
                count += 1

        for point in hand:
            x = int(point.x * frame.shape[1])
            y = int(point.y * frame.shape[0])
            cv2.circle(frame, (x, y), 7, (0, 255, 0), -1)

        cv2.putText(
            frame,
            "Fingers: " + str(count),
            (30, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (0, 255, 0),
            3
        )

        if count == 1:
            command = '1'
        elif count == 2:
            command = '2'
        elif count == 3:
            command = '3'

    if command != last_command:
        arduino.write(command.encode())
        last_command = command

    cv2.imshow("Hand Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
camera.release()
tracker.close()
arduino.close()
cv2.destroyAllWindows()
