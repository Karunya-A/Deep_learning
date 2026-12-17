
# 1. Import Libraries

import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image, ImageOps


# 2. Load Trained CNN Model

model = tf.keras.models.load_model("mnist_cnn.keras")


# 3. Create Web Application

st.title("MNIST Digit Classifier")

st.write("Upload a handwritten digit image")


# 4. Upload Image

upload_file = st.file_uploader(
    "Upload Image",
    type=["png", "jpg", "jpeg"]
)


# 5. Process Uploaded Image

if upload_file is not None:

    image = Image.open(upload_file).convert("L")

    st.image(image, caption="Uploaded Image")

    image = image.resize((28, 28))


    # 6. Convert Image into Array

    image_array = np.array(image)


    # 7. Invert Image

    image_array = 255 - image_array


    # 8. Normalize Image

    image_array = image_array / 255.0


    # 9. Reshape Image

    image_array = image_array.reshape(1, 28, 28, 1)


    # 10. Predict Image

    prediction = model.predict(image_array)

    predicted_digit = np.argmax(prediction)


    # 11. Display Result

    st.success(f"Predicted Digit: {predicted_digit}")

    confidence = np.max(prediction) * 100

    st.write(f"Confidence: {confidence:.2f}%")






























          
