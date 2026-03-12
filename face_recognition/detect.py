import cv2
import numpy as np
from deepface import DeepFace
from face_utils import load_known_embeddings, match_face
from datetime import datetime
import os

# ================== CONSTANTS ==================
MIN_FACE_SIZE = 100
MATCH_THRESHOLD = 0.55
DISPLAY_SCALE = 0.7

# ================== ATTENDANCE (CSV) ==================
def log_attendance_to_csv(name):
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")

    file_exists = os.path.exists("attendance.csv")

    with open("attendance.csv", "a") as f:
        if not file_exists:
            f.write("Name,Date,Time\n")
        f.write(f"{name},{date_str},{time_str}\n")

    print(f"[✓] Attendance marked for {name} at {time_str}")

# ================== MAIN FUNCTION ==================
def main():
    # Open camera
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("❌ Camera error")
        return

    # Load known face embeddings
    known_faces = load_known_embeddings()
    if not known_faces:
        print("❌ No registered faces. Run register.py first")
        return

    print(f"✅ Loaded {len(known_faces)} known faces")
    print("🔍 Starting detection... Press ESC to quit")

    # Load Haarcascade ONCE
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    if face_cascade.empty():
        print("❌ Haarcascade file not loaded")
        return

    cv2.namedWindow("Face Recognition", cv2.WINDOW_NORMAL)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("⚠️ Frame error")
            break

        frame = cv2.flip(frame, 1)

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            if w < MIN_FACE_SIZE:
                continue

            face_img = frame[y:y+h, x:x+w]

            try:
                # DeepFace embedding (SAFE MODE)
                embedding = DeepFace.represent(
                    face_img,
                    model_name="Facenet",
                    enforce_detection=False
                )[0]["embedding"]

                name, dist = match_face(
                    np.array(embedding),
                    known_faces,
                    MATCH_THRESHOLD
                )

                confidence = max(0, 1 - dist)

                if confidence > 0.7:
                    label = f"{name} ({confidence:.0%})"
                    color = (0, 255, 0)
                    log_attendance_to_csv(name)
                else:
                    label = "Unknown"
                    color = (0, 0, 255)

                cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                cv2.putText(
                    frame,
                    label,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    color,
                    2
                )

            except Exception as e:
                print(f"⚠️ Recognition error: {e}")
                continue

        cv2.imshow("Face Recognition", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC key
            break

    cap.release()
    cv2.destroyAllWindows()

# ================== RUN ==================
if __name__ == "__main__":
    main()