# train_embeddings.py
import os
import cv2
import pickle
from face_reco import get_embedding

dataset_path = "dataset/Likitha"
embeddings = []

for img_name in os.listdir(dataset_path):
    img_path = os.path.join(dataset_path, img_name)
    img = cv2.imread(img_path)
    face = cv2.resize(img, (160,160))
    emb = get_embedding(face)
    embeddings.append(emb)

# Save embeddings
with open("embeddings.pkl", "wb") as f:
    pickle.dump({"name": "Likitha", "embeddings": embeddings}, f)

print("Embeddings saved in embeddings.pkl")
