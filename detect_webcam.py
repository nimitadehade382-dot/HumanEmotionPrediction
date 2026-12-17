"""
Local webcam emotion detection with smoothing.
Run: python detect_webcam.py
Press 'q' to quit.
"""
import cv2
from collections import deque, Counter
from emotion_service import analyze_image

SKIP_FRAMES = 5     # analyze every 5th frame
HISTORY_SIZE = 5    # smooth over last 5 predictions


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Cannot open webcam")
        return

    frame_count = 0
    last_results = []
    history = deque(maxlen=HISTORY_SIZE)

    print("✅ Webcam started — press 'q' to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        if frame_count % SKIP_FRAMES == 0:
            try:
                last_results = analyze_image(frame)
                if last_results:
                    history.append(last_results[0]["emotion"])
            except Exception as e:
                print(f"Analyze skipped: {e}")

        stable = Counter(history).most_common(1)[0][0] if history else None

        for r in last_results:
            b = r["box"]
            x, y, w, h = b["x"], b["y"], b["w"], b["h"]
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            label = f"{stable or r['emotion']} {r['confidence']:.0f}%"
            cv2.putText(
                frame, label, (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2
            )

        cv2.imshow("Emotion Detector — press q to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()