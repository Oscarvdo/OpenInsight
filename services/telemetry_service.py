import time

from storage.risk_history import save_risk_history

from storage.dataset_logger import save_behavioral_sample


class TelemetryService:
    """
    Handles temporal telemetry and dataset logging.

    Responsible for:
    - risk history persistence
    - behavioral dataset samples
    - sampling frequency control
    """

    def __init__(self, sample_interval=1.0):
        self.sample_interval = sample_interval
        self.last_risk_history_save = 0
        self.last_dataset_sample_save = 0

    def record_risk_history(
        self,
        session_context,
        engine_type,
        risk_score,
        risk_level,
        found,
        fatigue_state,
        distraction_state,
        yawn_state
    ):
        current_time = time.time()

        if current_time - self.last_risk_history_save < self.sample_interval:
            return

        save_risk_history(
            session_id=session_context["session_id"],
            operator_id=session_context["operator_id"],
            engine_type=engine_type,
            risk_score=risk_score,
            risk_level=risk_level,
            fatigue_state=fatigue_state if found else "NO FACE",
            distraction_state=distraction_state if found else "NO FACE",
            yawn_state=yawn_state if found else "NO FACE"
        )

        self.last_risk_history_save = current_time

    def record_behavioral_sample(
        self,
        session_context,
        engine_type,
        found,
        ear,
        mar,
        risk_score,
        risk_level,
        fatigue_state,
        distraction_state,
        yawn_state,
        no_face_state
    ):
        current_time = time.time()

        if current_time - self.last_dataset_sample_save < self.sample_interval:
            return

        save_behavioral_sample(
            session_id=session_context["session_id"],
            operator_id=session_context["operator_id"],
            engine_type=engine_type,
            ear=ear if found else 0.0,
            mar=mar if found else 0.0,
            risk_score=risk_score,
            risk_level=risk_level,
            fatigue_state=fatigue_state if found else "NO FACE",
            distraction_state=distraction_state if found else "NO FACE",
            yawn_state=yawn_state if found else "NO FACE",
            no_face_state=no_face_state
        )

        self.last_dataset_sample_save = current_time

    def record_all(
        self,
        session_context,
        engine_type,
        found,
        ear,
        mar,
        risk_score,
        risk_level,
        fatigue_state,
        distraction_state,
        yawn_state,
        no_face_state
    ):
        self.record_risk_history(
            session_context=session_context,
            engine_type=engine_type,
            risk_score=risk_score,
            risk_level=risk_level,
            found=found,
            fatigue_state=fatigue_state,
            distraction_state=distraction_state,
            yawn_state=yawn_state
        )

        self.record_behavioral_sample(
            session_context=session_context,
            engine_type=engine_type,
            found=found,
            ear=ear,
            mar=mar,
            risk_score=risk_score,
            risk_level=risk_level,
            fatigue_state=fatigue_state,
            distraction_state=distraction_state,
            yawn_state=yawn_state,
            no_face_state=no_face_state
        )