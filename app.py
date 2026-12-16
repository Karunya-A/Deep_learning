#import libraries

import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import image,imageOps

#load trained CNN model

model  = tf.keras.models.load_model("mnist_cnn.keras")

#create webapplication

st.title("MNIST Digit Classifier")
st.write("upload a handwritten digit image")

#upload image

upload_file = st.file_uploader(
  "Upload Image",
  type = ["png",jpg","jpeg"]
  )
#process upload image

if upload_file is not Non:
          image = Image.open(upload_file).convert("L")
          st.image(image,caption = "Upload Image")
          image = image.resize((28,28))

#convert image into array

image_array = 255-image_array

#normalize image

image_array = image_array/255.0

#reshape image

image_array = image_array.reshape(1,28,28,1)

#predict image

prediction = model.predict(image_array)
predict_digit = np.argmax(prediction)*100

#Display result

st.suces("f



































          
