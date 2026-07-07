import math
import time

from config import (
    EAR_THRESHOLD,
    EYES_CLOSED_SECONDS
)


# =========================
# EYE LANDMARKS
# =========================
#
# MediaPipe FaceMesh landmark indices
# used to estimate eye opening.
#
# Each eye uses 6 landmark points.
#

LEFT_EYE = [
    33,
    160,
    158,
    133,
    153,
    144
]

RIGHT_EYE = [
    362,
    385,
    387,
    263,
    373,
    380
]


# =========================
# FATIGUE STATE VARIABLES
# =========================

# Stores the timestamp when
# eyes first became closed.
eye_closed_start = None


def distance(p1, p2):
    """
    Calculate Euclidean distance
    between two points.

    Parameters:
    p1, p2:
        Tuple coordinates (x, y)

    Returns:
    float
    """

    return math.dist(p1, p2)


def calculate_ear(eye_points):
    """
    Calculate Eye Aspect Ratio (EAR).

    EAR measures how open or closed
    the eye is.

    Higher EAR:
        eye open

    Lower EAR:
        eye closed

    Parameters:
    eye_points:
        List containing
        6 eye landmark coordinates.

    Returns:
    EAR value
    """

    # =========================
    # UNPACK LANDMARKS
    # =========================

    p1, p2, p3, p4, p5, p6 = eye_points

    # =========================
    # VERTICAL DISTANCES
    # =========================

    vertical_1 = distance(p2, p6)

    vertical_2 = distance(p3, p5)

    # =========================
    # HORIZONTAL DISTANCE
    # =========================

    horizontal = distance(p1, p4)

    # =========================
    # EAR FORMULA
    # =========================

    ear = (
        vertical_1 + vertical_2
    ) / (2.0 * horizontal)

    return ear


def analyze_fatigue(ear):
    """
    Analyze fatigue state
    using EAR persistence over time.

    Parameters:
    ear:
        Current Eye Aspect Ratio.

    Returns:
    status:
        NORMAL
        EYES CLOSED
        FATIGUE ALERT

    closed_duration:
        Seconds eyes remained closed.
    """

    global eye_closed_start

    # =========================
    # CURRENT TIME
    # =========================

    current_time = time.time()

    # =========================
    # EYES CLOSED
    # =========================

    if ear < EAR_THRESHOLD:

        # First frame where
        # eyes became closed.
        if eye_closed_start is None:
            eye_closed_start = current_time

        # Closed-eye duration.
        closed_duration = (
            current_time - eye_closed_start
        )

        # =========================
        # FATIGUE ALERT
        # =========================

        if closed_duration >= EYES_CLOSED_SECONDS:

            return (
                "FATIGUE ALERT",
                closed_duration
            )

        # =========================
        # EYES CLOSED ONLY
        # =========================

        return (
            "EYES CLOSED",
            closed_duration
        )

    # =========================
    # RESET STATE
    # =========================

    eye_closed_start = None

    return "NORMAL", 0.0