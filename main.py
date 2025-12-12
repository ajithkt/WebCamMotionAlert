import glob
import os
from threading import Thread
import cv2
import time
from emailing import send_email

video = cv2.VideoCapture(0)
time.sleep(1)

first_frame = None
state_list=[]
count = 1
image_with_object =None

def clean_folder():
    files = glob.glob("images/*png")
    for file in files:
        os.remove(file)

while True:
    state =0
    status, frame = video.read()

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur_frame = cv2.GaussianBlur(gray_frame , (21,21),0)
    if first_frame is None:
        first_frame=blur_frame

    delta_frame = cv2.absdiff(first_frame, blur_frame)
    thresh_frame = cv2.threshold(delta_frame, 40, 255, cv2.THRESH_BINARY)[1]
    dilate_frame = cv2.dilate(thresh_frame, None, iterations=2)

    contours, check = cv2.findContours(dilate_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        if cv2.contourArea(contour) < 5000:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        rectangle = cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 5)
        if rectangle.any():
            state = 1
            cv2.imwrite(f"images/{count}.png", frame)
            count = count + 1
            all_images = glob.glob("images/*.png")
            index = int(len(all_images)/2)
            image_with_object = all_images[index]

    state_list.append(state)
    state_list = state_list[-2:]
    if state_list[0] == 1 and state_list[1] == 0:
        send_email_thread = Thread(target=send_email, args=(image_with_object,))
        send_email_thread.daemon = True
        clean_email_thread = Thread(target=clean_folder)
        clean_email_thread.daemon = True
        send_email_thread.start()

    cv2.imshow("video", frame)
    key = cv2.waitKey(1)

    if key == ord("q"):
        break

video.release()
clean_email_thread.start()