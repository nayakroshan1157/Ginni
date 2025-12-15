
# import cv2
# import numpy as np
# from PIL import Image #pillow package
# import os

# path = 'engine\\auth\\samples' # Path for samples already taken

# recognizer = cv2.face.LBPHFaceRecognizer_create() # Local Binary Pattrns Histograms
# detector = cv2.CascadeClassifier("engine\\auth\\haarcascade_frontalface_default.xml")
# #Haar Cascade classifier is an effective object detection approach


# def Images_And_Labels(path): # function to fetch the images and labels

#     imagePaths = [os.path.join(path,f) for f in os.listdir(path)]     
#     faceSamples=[]
#     ids = []

#     for imagePath in imagePaths: # to iterate particular image path

#         gray_img = Image.open(imagePath).convert('L') # convert it to grayscale
#         img_arr = np.array(gray_img,'uint8') #creating an array

#         id = int(os.path.split(imagePath)[-1].split(".")[1])
#         faces = detector.detectMultiScale(img_arr)

#         for (x,y,w,h) in faces:
#             faceSamples.append(img_arr[y:y+h,x:x+w])
#             ids.append(id)

#     return faceSamples,ids

# print ("Training faces. It will take a few seconds. Wait ...")

# faces,ids = Images_And_Labels(path)
# recognizer.train(faces, np.array(ids))

# recognizer.write('engine\\auth\\trainer\\trainer.yml')  # Save the trained model as trainer.yml

# print("Model trained, Now we can recognize your face.")


import cv2
import numpy as np
from PIL import Image
import os

# Base folder (engine/auth)
base_path = os.path.dirname(os.path.abspath(__file__))

# Correct absolute paths
samples_path = os.path.join(base_path, "samples")
xml_path = os.path.join(base_path, "haarcascade_frontalface_default.xml")
trainer_path = os.path.join(base_path, "trainer", "trainer.yml")

recognizer = cv2.face.LBPHFaceRecognizer_create()
detector = cv2.CascadeClassifier(xml_path)

def Images_And_Labels(path):
    imagePaths = [os.path.join(path, f) for f in os.listdir(path)]
    faceSamples = []
    ids = []

    for imagePath in imagePaths:
        gray_img = Image.open(imagePath).convert('L')
        img_arr = np.array(gray_img, 'uint8')

        # Extract numeric id: face.<ID>.<count>.jpg
        id = int(os.path.split(imagePath)[-1].split(".")[1])

        faces = detector.detectMultiScale(img_arr)

        for (x, y, w, h) in faces:
            faceSamples.append(img_arr[y:y + h, x:x + w])
            ids.append(id)

    return faceSamples, ids

print("Training faces. It will take a few seconds. Wait ...")

faces, ids = Images_And_Labels(samples_path)
recognizer.train(faces, np.array(ids))

# Create trainer folder if not exists
trainer_dir = os.path.join(base_path, "trainer")
if not os.path.exists(trainer_dir):
    os.makedirs(trainer_dir)

recognizer.write(trainer_path)

print("Model trained! Now we can recognize your face.")
