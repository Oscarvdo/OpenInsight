import cv2
import mediapipe as mp

from vision.fatigue import (
    LEFT_EYE,
    RIGHT_EYE,
    calculate_ear
)

from vision.yawn import (
    MOUTH,
    calculate_mar
)


# =========================
# MEDIAPIPE FACEMESH
# =========================

try:
    mp_face_mesh = mp.solutions.face_mesh

except AttributeError:
    from mediapipe.python.solutions import face_mesh
    mp_face_mesh = face_mesh


# =========================
# FACEMESH MODEL
# =========================

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)


def draw_landmarks(frame):
    """
    Detect facial landmarks and calculate:
    - EAR (Eye Aspect Ratio)
    - MAR (Mouth Aspect Ratio)

    Returns:
    - frame
    - found
    - ear
    - points
    - mar
    """

    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    results = face_mesh.process(
        rgb_frame
    )

    if not results.multi_face_landmarks:
        return frame, False, None, None, None

    h, w, _ = frame.shape

    face_landmarks = results.multi_face_landmarks[0]

    points = []

    for landmark in face_landmarks.landmark:

        x = int(landmark.x * w)
        y = int(landmark.y * h)

        points.append((x, y))

    left_eye_points = [
        points[i]
        for i in LEFT_EYE
    ]

    right_eye_points = [
        points[i]
        for i in RIGHT_EYE
    ]

    mouth_points = [
        points[i]
        for i in MOUTH
    ]

    left_ear = calculate_ear(
        left_eye_points
    )

    right_ear = calculate_ear(
        right_eye_points
    )

    ear = (
        left_ear + right_ear
    ) / 2.0

    mar = calculate_mar(
        mouth_points
    )

    for point in (
        left_eye_points
        + right_eye_points
        + mouth_points
    ):

        cv2.circle(
            frame,
            point,
            1,
            (80, 220, 80),
            -1
        )

    return frame, True, ear, points, mar