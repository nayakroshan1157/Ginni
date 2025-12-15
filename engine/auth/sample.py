# # import cv2
# # import os

# # cam = cv2.VideoCapture(0, cv2.CAP_DSHOW) #create a video capture object which is helpful to capture videos through webcam
# # cam.set(3, 640) # set video FrameWidth
# # cam.set(4, 480) # set video FrameHeight

# # base_path = os.path.dirname(os.path.abspath(__file__))
# # xml_path = os.path.join(base_path, "haarcascade_frontalface_default.xml")

# # detector = cv2.CascadeClassifier(xml_path)

# # # detector = cv2.CascadeClassifier('engine\\auth\\haarcascade_frontalface_default.xml')
# # #Haar Cascade classifier is an effective object detection approach

# # face_id = input("Enter a Numeric user ID  here:  ")
# # #Use integer ID for every new face (0,1,2,3,4,5,6,7,8,9........)

# # print("Taking samples, look at camera ....... ")
# # count = 0 # Initializing sampling face count

# # while True:

# #     ret, img = cam.read() #read the frames using the above created object
# #     converted_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #The function converts an input image from one color space to another
# #     faces = detector.detectMultiScale(converted_image, 1.3, 5)

# #     for (x,y,w,h) in faces:

# #         cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2) #used to draw a rectangle on any image
# #         count += 1

        
# #         cv2.imwrite("engine\\auth\\samples\\face." + str(face_id) + '.' + str(count) + ".jpg", converted_image[y:y+h,x:x+w])
# #         # To capture & Save images into the datasets folder

# #         cv2.imshow('image', img) #Used to display an image in a window

# #     k = cv2.waitKey(100) & 0xff # Waits for a pressed key
# #     if k == 27: # Press 'ESC' to stop
# #         break
# #     elif count >= 100: # Take 50 sample (More sample --> More accuracy)
# #          break

# # print("Samples taken now closing the program....")
# # cam.release()
# # cv2.destroyAllWindows()




# import cv2
# import os

# cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
# cam.set(3, 640)
# cam.set(4, 480)

# # Correct path for XML
# base_path = os.path.dirname(os.path.abspath(__file__))
# xml_path = os.path.join(base_path, "haarcascade_frontalface_default.xml")

# detector = cv2.CascadeClassifier(xml_path)

# # Create samples directory if not exists
# samples_dir = os.path.join(base_path, "samples")
# if not os.path.exists(samples_dir):
#     os.makedirs(samples_dir)

# face_id = input("Enter a Numeric user ID here: ")

# print("Taking samples, look at camera ....... ")
# count = 0

# while True:
#     ret, img = cam.read()
#     converted_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     faces = detector.detectMultiScale(converted_image, 1.3, 5)

#     for (x, y, w, h) in faces:

#         cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
#         count += 1

#         save_path = os.path.join(samples_dir, f"face.{face_id}.{count}.jpg")
#         cv2.imwrite(save_path, converted_image[y:y + h, x:x + w])

#         cv2.imshow('image', img)

#     k = cv2.waitKey(100) & 0xff
#     if k == 27:
#         break
#     elif count >= 100:
#         break

# print("Samples taken now closing the program....")
# cam.release()
# cv2.destroyAllWindows()


import cv2
import os

base_path = os.path.dirname(os.path.abspath(__file__))
users_file = os.path.join(base_path, "users.txt")

# Create users.txt if not exists
if not os.path.exists(users_file):
    open(users_file, "w").close()

# Load existing users
users = {}
if os.path.getsize(users_file) > 0:
    with open(users_file, "r") as f:
        for line in f:
            uid, name = line.strip().split(",")
            users[int(uid)] = name

# Ask for user name
name = input("Enter user name: ")

# Auto assign new ID
if len(users) == 0:
    user_id = 1
else:
    user_id = max(users.keys()) + 1

# Save name + id
with open(users_file, "a") as f:
    f.write(f"{user_id},{name}\n")

print(f"Assigned ID {user_id} to user {name}")

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(3, 640)
cam.set(4, 480)

xml_path = os.path.join(base_path, "haarcascade_frontalface_default.xml")
detector = cv2.CascadeClassifier(xml_path)

samples_dir = os.path.join(base_path, "samples")
if not os.path.exists(samples_dir):
    os.makedirs(samples_dir)

print("Taking samples, look at camera .......")
count = 0

while True:
    ret, img = cam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        cv2.imwrite(os.path.join(samples_dir, f"face.{user_id}.{count}.jpg"), gray[y:y+h, x:x+w])
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.imshow('image', img)

    k = cv2.waitKey(100) & 0xff
    if k == 27 or count >= 100:
        break

print("Done capturing!")
cam.release()
cv2.destroyAllWindows()

