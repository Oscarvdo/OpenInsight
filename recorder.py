import cv2
import time

from datetime import datetime
from pathlib import Path

from config import (
    SEGMENT_DURATION,
    VIDEO_WIDTH,
    VIDEO_HEIGHT,
    VIDEO_FPS
)


class VideoRecorder:
    """
    Handles continuous segmented video recording.

    The system records video in short segments instead of one large file.

    Example output:
    videos/continuous/2026-05-19/20260519_153000.mp4
    """

    def __init__(
        self,
        width=VIDEO_WIDTH,
        height=VIDEO_HEIGHT,
        fps=VIDEO_FPS
    ):
        """
        Initialize video recorder settings.
        """

        self.width = width
        self.height = height
        self.fps = fps

        self.writer = None
        self.segment_start_time = None
        self.current_filename = None

        self.start_new_segment()

    def start_new_segment(self):
        """
        Start a new video segment file.
        """

        if self.writer is not None:
            self.writer.release()

        day_folder = datetime.now().strftime("%Y-%m-%d")

        folder_path = Path("videos") / "continuous" / day_folder
        folder_path.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        self.current_filename = str(
            folder_path / f"{timestamp}.mp4"
        )

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        self.writer = cv2.VideoWriter(
            self.current_filename,
            fourcc,
            self.fps,
            (self.width, self.height)
        )

        self.segment_start_time = time.time()

        print(f"[INFO] Recording: {self.current_filename}")

    def write_frame(self, frame):
        """
        Write one frame to the current video segment.
        """

        elapsed = time.time() - self.segment_start_time

        if elapsed >= SEGMENT_DURATION:
            self.start_new_segment()

        self.writer.write(frame)

    def get_current_file(self):
        """
        Return the current active video segment path.
        """

        return self.current_filename

    def release(self):
        """
        Safely release the current video writer.
        """

        if self.writer is not None:
            self.writer.release()