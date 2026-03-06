import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Load model
model = tf.keras.models.load_model("models/garbage_model.h5")

# Class labels
classes = ['cardboard','glass','metal','paper','plastic','trash']

# Title
st.title("♻️ RecycleVision - Garbage Classification")

st.write("Upload an image of garbage to classify it.")

# Upload image
uploaded_file = st.file_uploader("Upload Garbage Image", type=["jpg","png","jpeg"])

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    img = image.resize((224,224))

    img_array = np.array(img)/255.0

    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    class_index = np.argmax(prediction)

    confidence = np.max(prediction)

    st.success(f"Prediction: {classes[class_index]}")

    st.write(f"Confidence: {confidence:.2f}")