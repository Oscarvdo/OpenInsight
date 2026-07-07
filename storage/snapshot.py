import cv2

from datetime import datetime
from pathlib import Path


def save_snapshot(frame, event_type):
    """
    Save a snapshot image for a detected event.
    """

    event_folder = event_type.lower().replace(" ", "_")

    day_folder = datetime.now().strftime("%Y-%m-%d")

    folder_path = Path("snapshots") / event_folder / day_folder

    folder_path.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = folder_path / f"{event_folder}_{timestamp}.jpg"

    cv2.imwrite(str(filename), frame)

    return str(filename)