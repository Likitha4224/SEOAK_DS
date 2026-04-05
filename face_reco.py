# face_reco.py
import cv2
import numpy as np
import tensorflow as tf

# Load MobileNetV2 for embeddings
base_model = tf.keras.applications.MobileNetV2(input_shape=(160,160,3),
                                               include_top=False,
                                               pooling='avg')

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def get_embedding(face_pixels):
    """Convert a face image into a vector embedding"""
    face_pixels = face_pixels.astype('float32')
    mean, std = face_pixels.mean(), face_pixels.std()
    face_pixels = (face_pixels - mean) / std
    samples = np.expand_dims(face_pixels, axis=0)
    yhat = base_model.predict(samples, verbose=0)
    return yhat[0]