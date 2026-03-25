import cv2
from fer import FER

# Start webcam
cap = cv2.VideoCapture(0)

# Emotion detector
detector = FER()

while True:
    ret, frame = cap.read()

    # Detect emotion
    emotions = detector.detect_emotions(frame)

    if emotions:
        emotion = detector.top_emotion(frame)
        print("Emotion:", emotion)

        cv2.putText(frame, str(emotion),
                    (50,50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(0,255,0),2)

    cv2.imshow("Emotion Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()