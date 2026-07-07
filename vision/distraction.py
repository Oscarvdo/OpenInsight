import time

from config import (
    DISTRACTION_THRESHOLD,
    DISTRACTION_SECONDS
)


# =========================
# FACE LANDMARKS
# =========================

# Nose tip landmark.
NOSE_TIP = 1

# Left side of face landmark.
LEFT_FACE = 234

# Right side of face landmark.
RIGHT_FACE = 454


# =========================
# DISTRACTION STATE
# =========================

# Stores timestamp when distraction started.
distraction_start = None


def analyze_distraction(points):
    """
    Analyze head orientation to detect distraction.

    Parameters:
    points:
        List containing all facial landmark coordinates.

    Returns:
    - NORMAL
    - LOOKING AWAY
    - DISTRACTION ALERT

    Also returns distraction duration in seconds.
    """

    global distraction_start

    # Nose X coordinate.
    nose_x = points[NOSE_TIP][0]

    # Face boundary coordinates.
    left_x = points[LEFT_FACE][0]
    right_x = points[RIGHT_FACE][0]

    # Estimate face width.
    face_width = right_x - left_x

    # Prevent division by zero.
    if face_width == 0:
        return "NORMAL", 0.0

    # Estimate face center.
    face_center_x = (left_x + right_x) / 2

    # Calculate normalized head offset.
    #
    # Larger offset:
    # face rotated further away from center.
    offset_ratio = abs(
        nose_x - face_center_x
    ) / face_width

    current_time = time.time()

    # If face rotation exceeds threshold:
    # consider operator distracted.
    if offset_ratio > DISTRACTION_THRESHOLD:

        # First distracted frame.
        if distraction_start is None:
            distraction_start = current_time

        # Calculate distraction duration.
        duration = current_time - distraction_start

        # Trigger distraction alert if
        # duration exceeds configured threshold.
        if duration >= DISTRACTION_SECONDS:
            return "DISTRACTION ALERT", duration

        # Operator looking away but alert
        # threshold not reached yet.
        return "LOOKING AWAY", duration

    # Reset distraction timer when face returns forward.
    distraction_start = None

    return "NORMAL", 0.0