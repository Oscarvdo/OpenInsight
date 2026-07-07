import time


class EventService:
    """
    Handles common event-processing behavior.

    Centralizes:
    - alert cooldown
    - lifecycle start/update/end
    - event orchestrator state
    - session metric registration
    - replay preparation
    """

    def __init__(
        self,
        alert_cooldown,
        replay_service,
        event_orchestrator,
        session_metrics
    ):
        self.alert_cooldown = alert_cooldown
        self.replay_service = replay_service
        self.event_orchestrator = event_orchestrator
        self.session_metrics = session_metrics
        self.last_alert_time = 0

    def should_alert(self):
        current_time = time.time()

        if current_time - self.last_alert_time >= self.alert_cooldown:
            self.last_alert_time = current_time
            return True

        return False

    def process_active_event(
        self,
        event_type,
        lifecycle,
        risk_score,
        risk_level,
        add_risk_callback
    ):
        if not self.event_orchestrator.is_active(event_type):
            add_risk_callback()

            self.session_metrics.register_event(event_type)

            lifecycle.start(
                risk_score=risk_score,
                risk_level=risk_level
            )

            self.event_orchestrator.mark_active(event_type)

        lifecycle.update(
            risk_score=risk_score,
            risk_level=risk_level
        )

    def process_inactive_event(
        self,
        event_type,
        lifecycle,
        video_buffer,
        frame,
        ear,
        explanation_builder
    ):
        if lifecycle.should_end():
            summary = lifecycle.end()

            pending_event = self.replay_service.prepare_event(
                video_buffer=video_buffer,
                frame=frame,
                event_type=event_type,
                ear=ear,
                summary=summary,
                explanation=explanation_builder(summary)
            )

            self.event_orchestrator.mark_inactive(event_type)

            return pending_event

        if not lifecycle.active:
            self.event_orchestrator.mark_inactive(event_type)

        return None