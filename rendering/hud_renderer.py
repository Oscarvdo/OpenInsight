import cv2


class HUDRenderer:
    """
    Handles all OpenCV HUD drawing.

    Visual style:
    - compact
    - less invasive
    - closer to industrial monitoring systems
    """

    def _draw_panel(
        self,
        frame,
        x,
        y,
        width,
        height,
        background_color=(20, 20, 20),
        alpha=0.50
    ):
        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (x, y),
            (x + width, y + height),
            background_color,
            -1
        )

        cv2.addWeighted(
            overlay,
            alpha,
            frame,
            1 - alpha,
            0,
            frame
        )

    def _put_text(
        self,
        frame,
        text,
        x,
        y,
        color=(255, 255, 255),
        scale=0.38,
        thickness=1
    ):
        cv2.putText(
            frame,
            text,
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            scale,
            color,
            thickness,
            cv2.LINE_AA
        )

    def draw_session_info(
        self,
        frame,
        risk_score,
        risk_level,
        total_events,
        peak_risk,
        average_risk,
        behavioral_anomaly_score
    ):
        h, w, _ = frame.shape

        panel_width = 210
        panel_height = 110

        x = w - panel_width - 10
        y = h - panel_height - 10

        self._draw_panel(
            frame,
            x,
            y,
            panel_width,
            panel_height,
            alpha=0.45
        )

        self._put_text(
            frame,
            "Session",
            x + 10,
            y + 20,
            (200, 220, 255),
            0.40,
            1
        )

        self._put_text(
            frame,
            f"Risk: {risk_score:.1f}",
            x + 10,
            y + 42
        )

        self._put_text(
            frame,
            f"Level: {risk_level}",
            x + 10,
            y + 62
        )

        self._put_text(
            frame,
            f"Events: {total_events} | Peak: {peak_risk:.1f}",
            x + 10,
            y + 82
        )

        self._put_text(
            frame,
            f"Avg: {average_risk:.1f} | AI: {behavioral_anomaly_score:.2f}",
            x + 10,
            y + 102,
            (180, 180, 255)
        )

    def draw_face_status(
        self,
        frame,
        operator_id,
        ear,
        mar,
        fatigue_status,
        closed_duration,
        distraction_status,
        distraction_duration,
        yawn_status,
        color,
        distraction_color,
        yawn_color
    ):
        h, w, _ = frame.shape

        panel_width = 190
        panel_height = 120

        panel_x = 10
        panel_y = h - panel_height - 10

        self._draw_panel(
            frame,
            panel_x,
            panel_y,
            panel_width,
            panel_height,
            alpha=0.45
        )

        self._put_text(
            frame,
            f"ID: {operator_id}",
            panel_x + 10,
            panel_y + 20,
            (255, 255, 255),
            0.38,
            1
        )

        self._put_text(
            frame,
            f"State: {fatigue_status}",
            panel_x + 10,
            panel_y + 40,
            color,
            0.38,
            1
        )

        self._put_text(
            frame,
            f"Closed: {closed_duration:.1f}s",
            panel_x + 10,
            panel_y + 60,
            color,
            0.35,
            1
        )

        self._put_text(
            frame,
            f"EAR: {ear:.3f}",
            panel_x + 10,
            panel_y + 78,
            color,
            0.35,
            1
        )

        self._put_text(
            frame,
            f"Dist: {distraction_status}",
            panel_x + 10,
            panel_y + 96,
            distraction_color,
            0.35,
            1
        )

        self._put_text(
            frame,
            f"MAR: {mar:.3f} | Yawn: {yawn_status}",
            panel_x + 10,
            panel_y + 114,
            yawn_color,
            0.34,
            1
        )

    def draw_fatigue_alert(
        self,
        frame,
        color
    ):
        h, w, _ = frame.shape

        banner_height = 34

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (0, 0),
            (w, banner_height),
            color,
            -1
        )

        cv2.addWeighted(
            overlay,
            0.55,
            frame,
            0.45,
            0,
            frame
        )

        self._put_text(
            frame,
            "FATIGUE",
            15,
            23,
            (255, 255, 255),
            0.55,
            2
        )

    def draw_distraction_alert(
        self,
        frame,
        distraction_color
    ):
        self._put_text(
            frame,
            "Distraction",
            15,
            52,
            distraction_color,
            0.42,
            1
        )

    def draw_yawn_alert(
        self,
        frame,
        yawn_color
    ):
        self._put_text(
            frame,
            "Yawn",
            15,
            72,
            yawn_color,
            0.42,
            1
        )

    def draw_no_face(
        self,
        frame,
        no_face_duration
    ):
        self._draw_panel(
            frame,
            10,
            10,
            180,
            62,
            (0, 0, 120),
            0.55
        )

        self._put_text(
            frame,
            "No face",
            20,
            34,
            (255, 255, 255),
            0.45,
            1
        )

        self._put_text(
            frame,
            f"{no_face_duration:.1f}s",
            20,
            58,
            (255, 255, 255),
            0.38,
            1
        )

    def draw_no_face_alert(
        self,
        frame
    ):
        self._put_text(
            frame,
            "No face alert",
            20,
            88,
            (0, 0, 255),
            0.42,
            1
        )