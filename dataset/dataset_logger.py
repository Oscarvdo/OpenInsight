import csv
from datetime import datetime
from pathlib import Path


DATASET_FOLDER = Path("dataset")
DATASET_FILE = DATASET_FOLDER / "behavioral_samples.csv"


def init_dataset_logger():
    """
    Create dataset folder and CSV header if needed.
    """

    DATASET_FOLDER.mkdir(parents=True, exist_ok=True)

    if not DATASET_FILE.exists():
        with open(DATASET_FILE, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "timestamp",
                "session_id",
                "operator_id",
                "engine_type",
                "ear",
                "mar",
                "risk_score",
                "risk_level",
                "fatigue_state",
                "distraction_state",
                "yawn_state",
                "no_face_state"
            ])


def save_behavioral_sample(
    session_id,
    operator_id,
    engine_type,
    ear,
    mar,
    risk_score,
    risk_level,
    fatigue_state,
    distraction_state,
    yawn_state,
    no_face_state
):
    """
    Save one behavioral sample for future AI training.
    """

    DATASET_FOLDER.mkdir(parents=True, exist_ok=True)

    with open(DATASET_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            session_id,
            operator_id,
            engine_type,
            ear,
            mar,
            risk_score,
            risk_level,
            fatigue_state,
            distraction_state,
            yawn_state,
            no_face_state
        ])