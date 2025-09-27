
import cv2

# Open the webcam (0 = default camera)
cap = cv2.VideoCapture(0)

# Load the Haar cascade for face detection
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_alt.xml")


while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    if ret==False:
        print("Failed to grab frame")
        break

    faces = face_cascade.detectMultiScale(gray_frame,1.3,5)

    for (x,y,w,h) in faces:
        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0),2)


    cv2.imshow("VideoFrame", frame)
   

    #Wait for user input -q, then you will stop the loop
    key_pressed = cv2.waitKey(1) & 0xFF

    if key_pressed==ord('q'):               #program will only stop when q is pressed
        break



cap.release()
cv2.destroyAllWindows()






































