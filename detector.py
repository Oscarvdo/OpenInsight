import cv2
import mediapipe as mp

mp_face_detection = mp.solutions.face_detection

face_detection = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
)

def detect_face(frame):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_detection.process(rgb_frame)

    if not results.detections:
        return frame, False

    h, w, _ = frame.shape

    for detection in results.detections:
        box = detection.location_data.relative_bounding_box

        x = int(box.xmin * w)
        y = int(box.ymin * h)
        width = int(box.width * w)
        height = int(box.height * h)

        cv2.rectangle(
            frame,
            (x, y),
            (x + width, y + height),
            (0, 255, 0),
            2
        )

    return frame, True