import time

from config import (

    MAX_RISK_SCORE,

    FATIGUE_RISK_POINTS,
    DISTRACTION_RISK_POINTS,
    YAWN_RISK_POINTS,

    RISK_DECAY_PER_SECOND,

    LOW_RISK_THRESHOLD,
    MEDIUM_RISK_THRESHOLD,
    HIGH_RISK_THRESHOLD,
    CRITICAL_RISK_THRESHOLD
)


# =========================
# GLOBAL RISK STATE
# =========================

# Current accumulated risk score.
risk_score = 0

# Last timestamp when decay was applied.
last_decay_time = time.time()


def apply_decay():
    """
    Slowly reduce accumulated risk score over time.

    Simulates recovery when no dangerous
    behavior is detected.
    """

    global risk_score
    global last_decay_time

    current_time = time.time()

    elapsed = current_time - last_decay_time

    # Risk reduction over elapsed time.
    decay_amount = elapsed * RISK_DECAY_PER_SECOND

    # Prevent negative score.
    risk_score = max(
        0,
        risk_score - decay_amount
    )

    last_decay_time = current_time


def add_fatigue_event():
    """
    Increase risk score for fatigue event.
    """

    global risk_score

    risk_score = min(
        MAX_RISK_SCORE,
        risk_score + FATIGUE_RISK_POINTS
    )


def add_distraction_event():
    """
    Increase risk score for distraction event.
    """

    global risk_score

    risk_score = min(
        MAX_RISK_SCORE,
        risk_score + DISTRACTION_RISK_POINTS
    )


def add_yawn_event():
    """
    Increase risk score for yawn event.
    """

    global risk_score

    risk_score = min(
        MAX_RISK_SCORE,
        risk_score + YAWN_RISK_POINTS
    )


def get_risk_score():
    """
    Return current risk score after applying decay.
    """

    apply_decay()

    return risk_score


def get_risk_level():
    """
    Convert numerical risk score into severity level.
    """

    score = get_risk_score()

    if score >= CRITICAL_RISK_THRESHOLD:
        return "CRITICAL"

    if score >= HIGH_RISK_THRESHOLD:
        return "HIGH"

    if score >= MEDIUM_RISK_THRESHOLD:
        return "MEDIUM"

    if score >= LOW_RISK_THRESHOLD:
        return "LOW"

    return "NORMAL"