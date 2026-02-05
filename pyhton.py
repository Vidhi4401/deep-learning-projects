# import tensorflow as tf
# from tensorflow import keras
# import cv2
# import numpy as np

# print("TensorFlow:", tf.__version__)
# print("Keras:", keras.__version__)
# print("OpenCV:", cv2.__version__)
# print("NumPy:", np.__version__)
import tensorflow as tf
from tensorflow import keras
import cv2
import numpy as np

model = keras.Sequential([
    keras.layers.Dense(32, activation='relu', input_shape=(8,)),
    keras.layers.Dense(1)
])

model.compile(optimizer='adam', loss='mse')

x = np.random.rand(10, 8)
y = np.random.rand(10, 1)

model.fit(x, y, epochs=1, verbose=0)
print("Everything works 🚀")
