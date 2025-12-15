# from sys import flags
# import time
# import cv2
# import pyautogui as p

# # import os

# def AuthenticateFace():

#     flag = ""
#     # Local Binary Patterns Histograms
#     recognizer = cv2.face.LBPHFaceRecognizer_create()

   

#     recognizer.read('engine\\auth\\trainer\\trainer.yml')  # load trained model
#     cascadePath = "engine\\auth\\haarcascade_frontalface_default.xml"
#     # initializing haar cascade for object detection approach
#     faceCascade = cv2.CascadeClassifier(cascadePath)

#     font = cv2.FONT_HERSHEY_SIMPLEX  # denotes the font type


#     id = 2  # number of persons you want to Recognize


#     names = ['', 'Roshan']  # names, leave first empty bcz counter starts from 0


#     cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # cv2.CAP_DSHOW to remove warning
#     cam.set(3, 640)  # set video FrameWidht
#     cam.set(4, 480)  # set video FrameHeight

#     # Define min window size to be recognized as a face
#     minW = 0.1*cam.get(3)
#     minH = 0.1*cam.get(4)

#     # flag = True

#     while True:

#         ret, img = cam.read()  # read the frames using the above created object

#         # The function converts an input image from one color space to another
#         converted_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#         faces = faceCascade.detectMultiScale(
#             converted_image,
#             scaleFactor=1.2,
#             minNeighbors=5,
#             minSize=(int(minW), int(minH)),
#         )

#         for(x, y, w, h) in faces:

#             # used to draw a rectangle on any image
#             cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

#             # to predict on every single image
#             id, accuracy = recognizer.predict(converted_image[y:y+h, x:x+w])

#             # Check if accuracy is less them 100 ==> "0" is perfect match
#             if (accuracy < 100):
#                 id = names[id]
#                 accuracy = "  {0}%".format(round(100 - accuracy))
#                 flag = 1
#             else:
#                 id = "unknown"
#                 accuracy = "  {0}%".format(round(100 - accuracy))
#                 flag = 0

#             cv2.putText(img, str(id), (x+5, y-5), font, 1, (255, 255, 255), 2)
#             cv2.putText(img, str(accuracy), (x+5, y+h-5),
#                         font, 1, (255, 255, 0), 1)

#         cv2.imshow('camera', img)

#         k = cv2.waitKey(10) & 0xff  # Press 'ESC' for exiting video
#         if k == 27:
#             break
#         # if flag == 1:
#         #     break
            

#     # Do a bit of cleanup
    
#     cam.release()
#     cv2.destroyAllWindows()
#     return flag

# AuthenticateFace()    




import cv2
import os
import pyautogui as p


def AuthenticateFace():

    # ==== FIXED: SAFE PATH HANDLING ====
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    MODEL_PATH = os.path.join(BASE_DIR, "trainer", "trainer.yml")
    CASCADE_PATH = os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")

    # ==== FACE RECOGNIZER ====
    recognizer = cv2.face.LBPHFaceRecognizer_create()

    if not os.path.exists(MODEL_PATH):
        print("ERROR: trainer.yml not found at:", MODEL_PATH)
        return 0

    recognizer.read(MODEL_PATH)

    # ==== CASCADE ====
    faceCascade = cv2.CascadeClassifier(CASCADE_PATH)
    font = cv2.FONT_HERSHEY_SIMPLEX

    # ==== USER NAMES ====
    # names = ['', 'Roshan','Sarmila']  # id=1 → Roshan

    # import os

    base_path = os.path.dirname(os.path.abspath(__file__))
    users_file = os.path.join(base_path, "users.txt")

    names = ['']  # index 0 empty

    # Load names in index order
    with open(users_file, "r") as f:
     for line in f:
        uid, name = line.strip().split(",")
        uid = int(uid)
        # Extend list if necessary
        while len(names) <= uid:
            names.append('')
        names[uid] = name


    # ==== OPEN CAMERA ====
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cam.set(3, 640)
    cam.set(4, 480)

    if not cam.isOpened():
        print("❌ ERROR: Camera not found!")
        return 0

    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    flag = 0  # 0 = not authenticated, 1 = success

    # ==== LOOP ====
    while True:
        ret, img = cam.read()
        if not ret:
            print("❌ ERROR: Failed to capture camera frame")
            break

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        faces = faceCascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(int(minW), int(minH))
        )

        for (x, y, w, h) in faces:

            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

            id, accuracy = recognizer.predict(gray[y:y + h, x:x + w])

            if accuracy < 80:  # More strict & accurate
                name = names[id]
                flag = 1
            else:
                name = "Unknown"
                flag = 0

            acc_text = f"{round(100 - accuracy)}%"

            cv2.putText(img, name, (x + 5, y - 5),
                        font, 1, (255, 255, 255), 2)
            cv2.putText(img, acc_text, (x + 5, y + h - 5),
                        font, 1, (255, 255, 0), 1)

        cv2.imshow("Face Authentication", img)

        key = cv2.waitKey(10) & 0xff
        if key == 27:  # ESC to exit
            break

        
        if flag == 1:
            break

    # Cleanup resources
    cam.release()
    cv2.destroyAllWindows()

    return flag


    # Run directly
if __name__ == "__main__":
    result = AuthenticateFace()
    if result == 1:
        print("✔ Face Authenticated Successfully")
    else:
        print("❌ Authentication Failed")



