import os
import cv2
import time
import uuid
import numpy as np
from numpy.linalg import norm
from deepface import DeepFace

# Directories
KNOWN_FACES_DIR = "known_faces"
EMBEDDINGS_DIR = "embeddings"
os.makedirs(KNOWN_FACES_DIR, exist_ok=True)
os.makedirs(EMBEDDINGS_DIR, exist_ok=True)

# ---------- Face Embedding & Matching ----------
def extract_embedding(image):
    try:
        emb = DeepFace.represent(img_path=image, model_name='Facenet', enforce_detection=False)[0]["embedding"]
        return np.array(emb)
    except:
        return None

def save_embeddings(name, embedding):
    np.save(os.path.join(EMBEDDINGS_DIR, f"{name}.npy"), embedding)

def load_known_embeddings():
    embeddings = {}
    for file in os.listdir(EMBEDDINGS_DIR):
        if file.endswith(".npy"):
            name = os.path.splitext(file)[0]
            embeddings[name] = np.load(os.path.join(EMBEDDINGS_DIR, file))
    return embeddings

def match_face(embedding, known_embeddings, threshold=0.7):
    best_name = "Unknown"
    min_dist = float("inf")
    for name, known_emb in known_embeddings.items():
        dist = norm(embedding - known_emb)
        if dist < min_dist:
            min_dist = dist
            best_name = name
    return (best_name if min_dist < threshold else "Unknown", min_dist)

# ---------- Face Registration ----------
def register_new_face(face_img, name, count):
    aligned = face_img
    embedding = extract_embedding(aligned)

    if embedding is not None:
        save_path = os.path.join(KNOWN_FACES_DIR, f"{name}_{count}.jpg")
        cv2.imwrite(save_path, aligned)
        return embedding
    return None

# ---------- Main Application ----------
def main():
    print("Starting camera... Press ESC to exit.")
    known_embeddings = load_known_embeddings()
    cap = cv2.VideoCapture(0)

    # Store unknown face embeddings and ID mappings
    unknown_face_ids = {}
    capture_counts = {}

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        faces = DeepFace.extract_faces(frame, detector_backend='opencv', enforce_detection=False)

        for face in faces:
            facial_area = face["facial_area"]
            x, y, w, h = facial_area['x'], facial_area['y'], facial_area['w'], facial_area['h']
            face_img = frame[y:y+h, x:x+w]

            if face_img.shape[0] < 60 or face_img.shape[1] < 60:
                continue

            embedding = extract_embedding(face_img)
            if embedding is None:
                continue

            name, dist = match_face(embedding, known_embeddings)

            if name == "Unknown":
                emb_key = tuple(np.round(embedding[:10], 2))  # unique hashable ID
                if emb_key not in unknown_face_ids:
                    new_id = f"user_{uuid.uuid4().hex[:6]}"
                    unknown_face_ids[emb_key] = new_id
                    capture_counts[emb_key] = 0
                    print(f"[INFO] New face detected: {new_id}")

                current_name = unknown_face_ids[emb_key]
                count = capture_counts[emb_key]

                if count < 10:
                    print(f"[INFO] Capturing sample {count+1}/10 for {current_name}")
                    saved_embedding = register_new_face(face_img, current_name, count+1)
                    if saved_embedding is not None:
                        capture_counts[emb_key] += 1

                        # Average embeddings and save after 10 samples
                        if capture_counts[emb_key] == 10:
                            # Collect all embeddings for this ID
                            all_embeddings = []
                            for i in range(1, 11):
                                img_path = os.path.join(KNOWN_FACES_DIR, f"{current_name}_{i}.jpg")
                                img = cv2.imread(img_path)
                                emb = extract_embedding(img)
                                if emb is not None:
                                    all_embeddings.append(emb)

                            if all_embeddings:
                                avg_embedding = np.mean(all_embeddings, axis=0)
                                save_embeddings(current_name, avg_embedding)
                                known_embeddings = load_known_embeddings()
                                print(f"[✅] Registration complete for {current_name}")
                    else:
                        print("[WARN] Failed to extract embedding.")
                else:
                    name = current_name

            # Draw box and name
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            label = f"{name} ({dist:.2f})" if name != "Unknown" else "Unknown"
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        cv2.imshow("Face Recognition", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
