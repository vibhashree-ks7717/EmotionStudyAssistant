import cv2
import time
from collections import Counter
from fer.fer import FER
from study_assistant import give_suggestion

print("Starting program...")

# Start camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera not detected!")
    exit()

print("Camera started successfully")

detector = FER()

emotion_history = []
last_update_time = 0
current_emotion = "Detecting..."

while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to capture frame")
        break

    emotions = detector.detect_emotions(frame)

    if emotions:

        emotion, score = detector.top_emotion(frame)

        # Ignore low confidence predictions
        if score > 0.6:

            emotion_history.append(emotion)

            if len(emotion_history) > 10:
                emotion_history.pop(0)

            # Stabilize emotion
            stable_emotion = Counter(emotion_history).most_common(1)[0][0]

            # Update every 2 seconds
            if time.time() - last_update_time > 2:
                current_emotion = stable_emotion
                last_update_time = time.time()

    suggestion = give_suggestion(current_emotion)

    cv2.putText(frame, f"Emotion: {current_emotion}",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,(0,255,0),2)

    cv2.putText(frame, suggestion,
                (20,80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,(255,255,255),2)

    cv2.imshow("AI Study Assistant", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
import cv2
import time
from collections import Counter
from fer.fer import FER
from study_assistant import give_suggestion

print("Starting program...")

# Start camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera not detected!")
    exit()

print("Camera started successfully")

detector = FER()

emotion_history = []
last_update_time = 0
current_emotion = "Detecting..."

while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to capture frame")
        break

    emotions = detector.detect_emotions(frame)

    if emotions:

        emotion, score = detector.top_emotion(frame)

        # Ignore low confidence predictions
        if score > 0.6:

            emotion_history.append(emotion)

            if len(emotion_history) > 10:
                emotion_history.pop(0)

            # Stabilize emotion
            stable_emotion = Counter(emotion_history).most_common(1)[0][0]

            # Update every 2 seconds
            if time.time() - last_update_time > 2:
                current_emotion = stable_emotion
                last_update_time = time.time()

    suggestion = give_suggestion(current_emotion)

    cv2.putText(frame, f"Emotion: {current_emotion}",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,(0,255,0),2)

    cv2.putText(frame, suggestion,
                (20,80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,(255,255,255),2)

    cv2.imshow("AI Study Assistant", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

#python main.py to run
