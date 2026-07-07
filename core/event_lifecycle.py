import time


class EventLifecycle:
    """
    Tracks the lifecycle of one behavioral event type.

    This version includes recovery behavior.

    Why recovery matters:
    - Prevents event spam.
    - Treats short interruptions as part of the same event.
    - Produces cleaner temporal events for analytics and AI training.

    Example:
    If the operator yawns, briefly closes the mouth,
    then yawns again within the recovery window,
    the system keeps it as one continuous event.
    """

    def __init__(self, event_type, recovery_seconds=5.0):
        self.event_type = event_type

        self.recovery_seconds = recovery_seconds

        self.active = False

        self.start_time = None
        self.end_time = None

        self.duration = 0.0

        self.peak_risk_score = 0.0
        self.risk_level = "NORMAL"

        self.last_active_time = None

    def start(self, risk_score, risk_level):
        """
        Start event if not already active.
        """

        current_time = time.time()

        if not self.active:
            self.active = True

            self.start_time = current_time
            self.end_time = None

            self.duration = 0.0

            self.peak_risk_score = risk_score
            self.risk_level = risk_level

        self.last_active_time = current_time

    def update(self, risk_score, risk_level):
        """
        Update active event duration, peak risk,
        and last active timestamp.
        """

        if self.active:
            current_time = time.time()

            self.duration = current_time - self.start_time

            self.last_active_time = current_time

            if risk_score > self.peak_risk_score:
                self.peak_risk_score = risk_score
                self.risk_level = risk_level

    def should_end(self):
        """
        Return True only if the event has been inactive
        longer than the recovery window.
        """

        if not self.active:
            return False

        if self.last_active_time is None:
            return False

        inactive_duration = time.time() - self.last_active_time

        return inactive_duration >= self.recovery_seconds

    def end(self):
        """
        End event and return summary.
        """

        if self.active:
            self.end_time = time.time()

            self.duration = self.end_time - self.start_time

            self.active = False

            return {
                "event_type": self.event_type,
                "start_time": self.start_time,
                "end_time": self.end_time,
                "duration": self.duration,
                "peak_risk_score": self.peak_risk_score,
                "risk_level": self.risk_level
            }

        return None