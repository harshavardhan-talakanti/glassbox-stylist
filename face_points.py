import time
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision

# load the face model I downloaded, video mode, just one face
options = vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="face_landmarker.task"),
    running_mode=vision.RunningMode.VIDEO,
    num_faces=1,
)
landmarker = vision.FaceLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)  # 0 = my USB webcam
start = time.time()

while True:
    ok, frame = cap.read()
    if not ok:
        print("Could not read from the camera")
        break

    # mediapipe wants RGB, opencv gives BGR
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    # video mode needs a timestamp in ms for every frame
    ms = int((time.time() - start) * 1000)
    result = landmarker.detect_for_video(image, ms)

    # points come back as 0-1, so scale them to pixels and draw a dot
    h, w = frame.shape[:2]
    for face in result.face_landmarks:
        for point in face:
            x, y = int(point.x * w), int(point.y * h)
            cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)

    cv2.imshow("GlassBox Stylist - face points", frame)

    # q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
landmarker.close()