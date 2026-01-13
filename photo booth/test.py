import cv2
cap = cv2.VideoCapture(0)
ret,frame = cap.read()
print(ret)
if ret:
    cv2.imshow("good",frame)
    cv2.waitKey(0)
else:
    print("not good")

cap.release()
cv2.destroyAllWindows()