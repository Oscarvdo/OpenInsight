from pathlib import Path
from datetime import datetime
import shutil


def save_event_reference(event_type, source_video_path):
    """
    Creates an event-organized copy of the current video segment.

    Example:
    videos/events/fatigue/2026-05-19/fatigue_20260519_170253.mp4
    """

    # Normalize event folder name.
    event_folder = event_type.lower().replace(" ", "_")

    # Current date folder.
    day_folder = datetime.now().strftime("%Y-%m-%d")

    # Destination folder.
    destination_folder = Path("videos") / "events" / event_folder / day_folder
    destination_folder.mkdir(parents=True, exist_ok=True)

    # Timestamped destination filename.
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    destination_file = destination_folder / f"{event_folder}_{timestamp}.mp4"

    # Copy current video segment into event folder.
    shutil.copy2(source_video_path, destination_file)

    return str(destination_file)