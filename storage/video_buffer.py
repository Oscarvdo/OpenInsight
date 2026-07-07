import cv2
import time
import subprocess

from collections import deque
from datetime import datetime
from pathlib import Path

from config import VIDEO_FPS


class VideoBuffer:
    """
    Circular frame buffer used for:
    - pre-event replay
    - post-event replay
    - temporal dataset generation
    """

    def __init__(self, buffer_seconds=15, fps=VIDEO_FPS):

        self.buffer_seconds = buffer_seconds
        self.fps = fps

        self.max_frames = int(buffer_seconds * fps)

        self.frames = deque(maxlen=self.max_frames)

        self.post_event_frames = []

        self.capturing_post_event = False

        self.post_event_target_frames = int(buffer_seconds * fps)

        print(
            f"[VideoBuffer] Initialized with "
            f"{self.buffer_seconds}s buffer, "
            f"{self.fps} FPS, "
            f"{self.max_frames} max frames."
        )

    def add_frame(self, frame):
        """
        Add frame into circular buffer.

        If post-event recording is active,
        also store frame into post-event list.
        """

        self.frames.append({
            "timestamp": time.time(),
            "frame": frame.copy()
        })

        if self.capturing_post_event:
            self.post_event_frames.append(frame.copy())

            if len(self.post_event_frames) % 30 == 0:
                print(
                    f"[VideoBuffer] Post-event frames captured: "
                    f"{len(self.post_event_frames)} / "
                    f"{self.post_event_target_frames}"
                )

    def start_post_event_capture(self):
        """
        Start capturing frames after event ends.
        """

        self.post_event_frames = []

        self.capturing_post_event = True

        print("[VideoBuffer] Post-event capture started.")

    def post_event_capture_complete(self):
        """
        Check if enough post-event frames were captured.
        """

        complete = (
            len(self.post_event_frames)
            >= self.post_event_target_frames
        )

        if complete:
            print("[VideoBuffer] Post-event capture complete.")

        return complete

    def stop_post_event_capture(self):
        """
        Stop post-event recording.
        """

        self.capturing_post_event = False

        print("[VideoBuffer] Post-event capture stopped.")

    def _create_writer(self, output_path, fps, width, height):
        """
        Create a temporary MP4 writer.

        OpenCV writes the initial file. FFmpeg converts it later
        into browser-compatible H264.
        """

        codec_candidates = [
            "mp4v",
            "avc1",
            "H264"
        ]

        for codec in codec_candidates:
            print(f"[VideoBuffer] Trying codec: {codec}")

            fourcc = cv2.VideoWriter_fourcc(*codec)

            writer = cv2.VideoWriter(
                str(output_path),
                fourcc,
                fps,
                (width, height)
            )

            if writer.isOpened():
                print(f"[VideoBuffer] Writer opened with codec: {codec}")
                return writer

            writer.release()

        print("[VideoBuffer] ERROR: Could not open video writer.")
        return None

    def _convert_to_h264(self, input_path):
        """
        Convert OpenCV MP4 output into browser-compatible H264 MP4.

        Uses:
        - libx264 video codec
        - yuv420p pixel format
        - faststart for web playback
        """

        h264_path = input_path.with_name(
            input_path.stem + "_h264.mp4"
        )

        command = [
            "ffmpeg",
            "-y",
            "-i", str(input_path),
            "-vcodec", "libx264",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(h264_path)
        ]

        print("[VideoBuffer] Running FFmpeg conversion:")
        print(" ".join(command))

        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if result.returncode == 0 and h264_path.exists():
            print(f"[VideoBuffer] H264 conversion successful: {h264_path}")
            return h264_path

        print("[VideoBuffer] WARNING: FFmpeg H264 conversion failed.")
        print("[VideoBuffer] FFmpeg stderr:")
        print(result.stderr)

        return input_path

    def export_clip(self, event_type):
        """
        Export:
        - buffered pre-event frames
        - post-event frames

        Returns:
        - browser-compatible H264 MP4 when FFmpeg succeeds
        - temporary MP4 fallback if conversion fails
        """

        print(f"[VideoBuffer] export_clip called for event: {event_type}")

        if not self.frames:
            print("[VideoBuffer] No frames available. Clip not exported.")
            return None

        event_folder = (
            event_type
            .lower()
            .replace(" ", "_")
        )

        day_folder = datetime.now().strftime("%Y-%m-%d")

        folder_path = (
            Path("replays")
            / event_folder
            / day_folder
        )

        folder_path.mkdir(
            parents=True,
            exist_ok=True
        )

        print(f"[VideoBuffer] Replay folder: {folder_path}")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        temp_output_path = (
            folder_path
            / f"{event_folder}_{timestamp}_raw.mp4"
        )

        first_frame = self.frames[0]["frame"]

        height, width, _ = first_frame.shape

        print(
            f"[VideoBuffer] Exporting clip "
            f"width={width}, height={height}, fps={self.fps}"
        )

        print(
            f"[VideoBuffer] Pre-event frames: {len(self.frames)}, "
            f"post-event frames: {len(self.post_event_frames)}"
        )

        writer = self._create_writer(
            output_path=temp_output_path,
            fps=self.fps,
            width=width,
            height=height
        )

        if writer is None:
            return None

        for item in self.frames:
            writer.write(item["frame"])

        for frame in self.post_event_frames:
            writer.write(frame)

        writer.release()

        print(f"[VideoBuffer] Raw clip saved: {temp_output_path}")

        h264_path = self._convert_to_h264(temp_output_path)

        print(f"[VideoBuffer] Final replay path: {h264_path}")

        return str(h264_path)