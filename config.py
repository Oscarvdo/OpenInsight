# =========================
# FATIGUE SETTINGS
# =========================

# EAR threshold used to determine
# if eyes are considered closed.
EAR_THRESHOLD = 0.21

# Seconds eyes must remain closed
# before triggering fatigue alert.
EYES_CLOSED_SECONDS = 2.0


# =========================
# YAWN SETTINGS
# =========================


# Mouth Aspect Ratio threshold.
# If MAR goes above this value,
# the mouth is considered significantly open.
MAR_THRESHOLD = 0.55


# Minimum duration in seconds required
# before the system considers the behavior
# a real yawn event.
YAWN_SECONDS = 2.0


# Minimum total score required
# to classify the behavior as a yawn event.
#
# The score combines:
# - mouth opening
# - eye behavior
# - duration
#
# This creates a more robust detection model
# than using a single threshold alone.
YAWN_SCORE_THRESHOLD = 70


# Score contribution when the mouth
# opening exceeds MAR_THRESHOLD.
YAWN_MAR_POINTS = 50


# Score contribution when the eyes
# appear partially closed during
# a possible yawn sequence.
YAWN_EAR_POINTS = 20


# Additional score contribution when
# the mouth remains open long enough
# to resemble a sustained yawn.
YAWN_DURATION_POINTS = 30

# =========================
# DISTRACTION SETTINGS
# =========================

# Head rotation sensitivity threshold.
DISTRACTION_THRESHOLD = 0.18

# Seconds operator must remain
# distracted before alert.
DISTRACTION_SECONDS = 3.0




# =========================
# VIDEO SETTINGS
# =========================

# Recording segment duration in seconds.
SEGMENT_DURATION = 60

# Video resolution.
VIDEO_WIDTH = 640
VIDEO_HEIGHT = 480

# Recording FPS.
VIDEO_FPS = 20


# =========================
# ALERT SETTINGS
# =========================

# Minimum seconds between
# voice alerts.
ALERT_COOLDOWN = 5


# =========================
# RISK ENGINE SETTINGS
# =========================

# Maximum possible risk score.
MAX_RISK_SCORE = 100

# Risk score increases.
FATIGUE_RISK_POINTS = 40
DISTRACTION_RISK_POINTS = 20
YAWN_RISK_POINTS = 15

# Risk score decay rate.
RISK_DECAY_PER_SECOND = 0.5


# =========================
# RISK LEVEL THRESHOLDS
# =========================

LOW_RISK_THRESHOLD = 20

MEDIUM_RISK_THRESHOLD = 40

HIGH_RISK_THRESHOLD = 60

CRITICAL_RISK_THRESHOLD = 80


# =========================
# NO FACE SETTINGS
# =========================

# Seconds without face before alert.
NO_FACE_SECONDS = 3.0


# =========================
# EVENT TYPES
# =========================

EVENT_FATIGUE = "FATIGUE ALERT"

EVENT_DISTRACTION = "DISTRACTION ALERT"

EVENT_YAWN = "YAWN ALERT"

EVENT_NO_FACE = "NO FACE ALERT"

# =========================
# DEMO OPERATOR / SESSION
# =========================

OPERATOR_ID = "operator_001"

OPERATOR_NAME = "Test Operator"

MACHINE_ID = "demo_unit_001"

# =========================
# ENGINE TYPES
# =========================

# Rule-based baseline engine.
# This is the current interpretable system
# based on EAR, MAR, head pose, thresholds,
# event lifecycle, and risk scoring.
ENGINE_THRESHOLD = "THRESHOLD_BASELINE"


# Future temporal AI engine.
# This will be used later for CNN/LSTM/Transformer
# comparison against the threshold baseline.
ENGINE_TEMPORAL_AI = "TEMPORAL_AI"