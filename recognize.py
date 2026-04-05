# recognize.py
import cv2
import pickle
import numpy as np
from face_reco import get_embedding

# Load embeddings
with open("embeddings.pkl", "rb") as f:
    data = pickle.load(f)

person_name = data["name"]
known_embeddings = data["embeddings"]

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]
        face = cv2.resize(face, (160,160))
        emb = get_embedding(face)
        sims = [cosine_similarity(emb, k) for k in known_embeddings]
        max_sim = max(sims)

        if max_sim > 0.6:
            label = f"{person_name} ({max_sim*100:.2f}%)"
            color = (0,255,0)
        else:
            label = "Unknown"
            color = (0,0,255)

        cv2.rectangle(frame, (x,y), (x+w,y+h), color, 2)
        cv2.putText(frame, label, (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    cv2.imshow("Face Recognition - Press ESC to Quit", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()