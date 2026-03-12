from flask import Flask, render_template, request, redirect
import cv2
import numpy as np
import os
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------------- DATABASE ----------------
conn = sqlite3.connect("database.db", check_same_thread=False)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER,
    date TEXT,
    time TEXT
)
""")
conn.commit()

# ---------------- FACE DETECTOR ----------------
face_detector = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# ---------------- HOME ----------------
@app.route("/")
def index():
    return render_template("index.html")

# ---------------- REGISTER USER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user_id = request.form["id"]
        name = request.form["name"]

        cam = cv2.VideoCapture(0)
        count = 0

        path = f"dataset/{name}_{user_id}"
        os.makedirs(path, exist_ok=True)

        while True:
            ret, img = cam.read()
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_detector.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                count += 1
                cv2.imwrite(f"{path}/{count}.jpg", gray[y:y+h, x:x+w])
                cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)

            cv2.imshow("Register Face", img)

            if cv2.waitKey(1) & 0xFF == ord('q') or count >= 30:
                break

        cam.release()
        cv2.destroyAllWindows()
        train_model()
        return redirect("/")

    return render_template("register.html")

# ---------------- TRAIN MODEL ----------------
def train_model():
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    faces = []
    ids = []

    for folder in os.listdir("dataset"):
        id = int(folder.split("_")[1])
        folder_path = os.path.join("dataset", folder)

        for img in os.listdir(folder_path):
            img_path = os.path.join(folder_path, img)
            gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            faces.append(gray)
            ids.append(id)

    os.makedirs("trainer", exist_ok=True)
    recognizer.train(faces, np.array(ids))
    recognizer.save("trainer/trainer.yml")

# ---------------- MARK ATTENDANCE ----------------
@app.route("/attendance")
def attendance():
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read("trainer/trainer.yml")

    cam = cv2.VideoCapture(0)

    while True:
        ret, frame = cam.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, 1.2, 5)

        for (x,y,w,h) in faces:
            id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

            if confidence < 70:
                now = datetime.now()
                cur.execute(
                    "INSERT INTO attendance VALUES (?,?,?)",
                    (id, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S"))
                )
                conn.commit()
                cam.release()
                cv2.destroyAllWindows()
                return redirect("/records")

        cv2.imshow("Attendance", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    return redirect("/")

# ---------------- VIEW RECORDS ----------------
@app.route("/records")
def records():
    data = cur.execute("SELECT * FROM attendance").fetchall()
    return render_template("attendance.html", data=data)

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
