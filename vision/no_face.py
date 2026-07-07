import time
from config import NO_FACE_SECONDS

no_face_start = None

def analyze_no_face(face_detected):
    global no_face_start

    current_time = time.time()

    if not face_detected:
        if no_face_start is None:
            no_face_start = current_time

        duration = current_time - no_face_start

        if duration >= NO_FACE_SECONDS:
            return "NO FACE ALERT", duration

        return "NO FACE", duration

    no_face_start = None
    return "NORMAL", 0.0