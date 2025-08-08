import cv2
import numpy as np

cap = cv2.VideoCapture(0)  # Try DirectShow backend

while True:
    ret,frame=cap.read()
    if not ret:
        break
    img=cv2.resize(frame,(640,640))
    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    lo_gr=np.array([90,50,50])
    up_gr=np.array([130,255,255])
    
    rg=cv2.inRange(rgb,lo_gr,up_gr)
    org=cv2.bitwise_and(img,img,mask=rg)
    cv2.imshow("masked",org)
    cv2.waitKey(0)
    cv2.destroyAllWindows()