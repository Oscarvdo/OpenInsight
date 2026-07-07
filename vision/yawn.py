import math
import time

from config import (
    MAR_THRESHOLD,
    YAWN_SECONDS,
    YAWN_SCORE_THRESHOLD,
    YAWN_MAR_POINTS,
    YAWN_EAR_POINTS,
    YAWN_DURATION_POINTS
)


MOUTH = [61, 81, 13, 291, 311, 14]

yawn_start = None


def distance(p1, p2):
    return math.dist(p1, p2)


def calculate_mar(mouth_points):
    p1, p2, p3, p4, p5, p6 = mouth_points

    vertical_1 = distance(p2, p6)
    vertical_2 = distance(p3, p5)
    horizontal = distance(p1, p4)

    return (vertical_1 + vertical_2) / (2.0 * horizontal)


def analyze_yawn(mar, ear):
    global yawn_start

    current_time = time.time()
    yawn_score = 0

    if mar > MAR_THRESHOLD:
        yawn_score += YAWN_MAR_POINTS

        if yawn_start is None:
            yawn_start = current_time

        duration = current_time - yawn_start

        if ear < 0.28:
            yawn_score += YAWN_EAR_POINTS

        if duration >= YAWN_SECONDS:
            yawn_score += YAWN_DURATION_POINTS

        if yawn_score >= YAWN_SCORE_THRESHOLD:
            return "YAWN ALERT", duration

        return "POSSIBLE YAWN", duration

    yawn_start = None
    return "NORMAL", 0.0