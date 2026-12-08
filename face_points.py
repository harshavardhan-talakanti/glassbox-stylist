import time
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
from face_shape import measure_face, guess_shape
from stylist_ai import ask_stylist, self_check

# load the face model I downloaded, video mode, just one face
options = vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="face_landmarker.task"),
    running_mode=vision.RunningMode.VIDEO,
    num_faces=1,
)
landmarker = vision.FaceLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)  # 0 = my USB webcam
start = time.time()

shape, m = None, None   # last face shape and measurements I saw
check_text = ""         # pass/fail line from the self check, shown on screen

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
        points = [(p.x * w, p.y * h) for p in face]
        for x, y in points:
            cv2.circle(frame, (int(x), int(y)), 1, (0, 255, 0), -1)

        m = measure_face(points)
        shape = guess_shape(m)
        label = f"Face shape: {shape} ({m['length_to_width']}, {m['jaw_to_width']})"
        cv2.putText(frame, label, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    cv2.putText(frame, "s = ask the stylist, q = quit", (10, h - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    if check_text:
        cv2.putText(frame, check_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imshow("GlassBox Stylist - face points", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

    # s = send my face shape to gemini, print the advice, check it
    if key == ord("s"):
        if shape is None:
            print("No face yet, look at the camera first")
            continue
        print(f"\nAsking the stylist about a {shape} face...")
        try:
            advice = ask_stylist(shape, m)
        except Exception as e:
            # gemini sometimes says it's busy (503), just try s again
            print("Gemini didn't answer:", e)
            check_text = "Stylist busy, press s again"
            continue
        check = self_check(advice, shape)
        print(advice)
        print("Self check:", check)
        check_text = "Self check: passed" if check["passed"] else "Self check: FAILED"

cap.release()
cv2.destroyAllWindows()
landmarker.close()