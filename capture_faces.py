# capture_faces.py
import cv2
import os

name = "Likitha"   # Your name
dataset_path = os.path.join("dataset", name)
os.makedirs(dataset_path, exist_ok=True)

cap = cv2.VideoCapture(0)
count = 0

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 
                                     'haarcascade_frontalface_default.xml')

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        face = frame[y:y+h, x:x+w]
        face = cv2.resize(face, (160,160))
        file_name = os.path.join(dataset_path, f"{count}.jpg")
        cv2.imwrite(file_name, face)
        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

    cv2.imshow("Capturing Faces - Press ESC to Quit", frame)
    if cv2.waitKey(1) == 27 or count >= 100:
        break

cap.release()
cv2.destroyAllWindows()
print(f"{count} face images saved in {dataset_path}")