import cv2
import numpy as np

def apply_color_filter(frame,filter_type):
    filtered_frame=frame.copy()
    if filter_type=="red_tint":
        filtered_frame[:,:,1]=0
        filtered_frame[:,:,0]=0
    elif filter_type=="blue_tint":
        filtered_frame[:,:,1]=0
        filtered_frame[:,:,2]=0
    elif filter_type=="green_tint":
        filtered_frame[:,:,0]=0
        filtered_frame[:,:,2]=0
    elif filter_type=="increase_red":
        filtered_frame[:,:,2]=cv2.add(filtered_frame[:,:,2],50)
    elif filter_type=="decrease_blue":
        filtered_frame[:,:,0]=cv2.subtract(filtered_frame[:,:,0],50)
    return filtered_frame
cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Camera not accessible")
    exit()
filter_type="original"
print("Press the following keys: ")
print("r- Red Tint")
print("b- Blue Tint")
print("g- Green Tint")
print("i- Increase Tint")
print("d- Decrease Blue")
print("o - Original")
print("q - quit")
while True:
    ret,frame=cap.read()
    if not ret:
        print("Unable to capture frame.")
        break
    filtered_frame=apply_color_filter(frame,filter_type)
    cv2.imshow("Live Camera: ",filtered_frame)
    key=cv2.waitKey(1) & 0xFF
    if key==ord('r'):
        filter_type="red_tint"
    elif key==ord('b'):
        filter_type="blue_tint"
    elif key==ord('g'):
        filter_type="green_tint"
    elif key==ord('i'):
        filter_type="increase_red"
    elif key==ord('d'):
        filter_type="decrease_blue"
    elif key==ord('o'):
        filter_type="original"
    elif key==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()