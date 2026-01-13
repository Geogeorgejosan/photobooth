import cv2
import time 
import numpy as np 
capture = cv2.VideoCapture(0)
photos = []
for i in range(3):
    print(f"get ready guys ^_^ {i+1}")
    time.sleep(2)

for c in range (3):
    ret,frame = capture.read()
    cv2.putText(frame,str(c),(250,250),cv2.FONT_HERSHEY_SIMPLEX, 4,(0,0,255),5)
    cv2.imshow("photo booth",frame)
    cv2.waitKey(1000)

ret,frame = capture.read()
photos.append(frame)
cv2.imshow("captured",frame)
cv2.waitkey(500)

capture.release()
cv2.destroyAllWindows()