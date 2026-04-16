import cv2 

cap = cv2.VideoCapture(0)

while True: 
    ret, frame = cap.read()

    if not ret: 
        break
    
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    hsv_orig, _, _ = cv2.split(hsv)

    h_visual_orig = cv2.applyColorMap(hsv_orig, cv2.COLORMAP_PARULA)
    
    cv2.imshow('WEBCAM EM TEMPO REAL', h_visual_orig)

    if cv2.waitKey(1000//30) & 0xFF == ord('q'):
        break

cap.release()

cv2.destroyAllWindows()