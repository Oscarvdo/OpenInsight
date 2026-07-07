import time


class SessionMetrics:
    """
    Tracks operational metrics during a monitoring session.

    Purpose:
    - Count events during one session.
    - Track peak risk.
    - Track average risk over time.
    - Prepare data for future session dashboards and thesis analytics.
    """

    def __init__(self):
        self.session_start_time = time.time()

        self.total_events = 0

        self.fatigue_events = 0
        self.distraction_events = 0
        self.yawn_events = 0
        self.no_face_events = 0

        self.peak_risk_score = 0.0

        self.risk_samples = []

    def update_risk(self, risk_score):
        """
        Store risk score sample over time.
        """

        self.risk_samples.append(risk_score)

        if risk_score > self.peak_risk_score:
            self.peak_risk_score = risk_score

    def register_event(self, event_type):
        """
        Count event by type.
        """

        self.total_events += 1

        if event_type == "FATIGUE ALERT":
            self.fatigue_events += 1

        elif event_type == "DISTRACTION ALERT":
            self.distraction_events += 1

        elif event_type == "YAWN ALERT":
            self.yawn_events += 1

        elif event_type == "NO FACE ALERT":
            self.no_face_events += 1

    def get_average_risk(self):
        """
        Return average risk score during session.
        """

        if not self.risk_samples:
            return 0.0

        return sum(self.risk_samples) / len(self.risk_samples)

    def get_session_duration(self):
        """
        Return session duration in seconds.
        """

        return time.time() - self.session_start_time

    def get_summary(self):
        """
        Return full session metrics summary.
        """

        return {
            "session_duration": self.get_session_duration(),
            "total_events": self.total_events,
            "fatigue_events": self.fatigue_events,
            "distraction_events": self.distraction_events,
            "yawn_events": self.yawn_events,
            "no_face_events": self.no_face_events,
            "peak_risk_score": self.peak_risk_score,
            "average_risk_score": self.get_average_risk()
        }