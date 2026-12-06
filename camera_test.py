import cv2

cap = cv2.VideoCapture(0)  # 0 = my USB webcam

while True:
    ok, frame = cap.read()
    if not ok:
        print("Could not read from the camera")
        break
    cv2.imshow("GlassBox Stylist - camera test", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
