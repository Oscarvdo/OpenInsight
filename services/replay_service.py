from storage.snapshot import save_snapshot
from storage.database import save_event


class ReplayService:
    """
    Handles event evidence persistence:
    - saves event snapshots
    - exports replay clips
    - persists event metadata

    Keeps replay and storage logic out of test_camera.py.
    """

    def prepare_event(
        self,
        video_buffer,
        frame,
        event_type,
        ear,
        summary,
        explanation
    ):
        snapshot_path = save_snapshot(
            frame=frame,
            event_type=event_type
        )

        video_buffer.start_post_event_capture()

        return {
            "event_type": event_type,
            "ear": ear,
            "summary": summary,
            "snapshot_path": snapshot_path,
            "explanation": explanation
        }

    def finalize_event(
        self,
        pending_event,
        video_buffer,
        session_context,
        risk_score,
        engine_type
    ):
        replay_clip_path = video_buffer.export_clip(
            event_type=pending_event["event_type"]
        )

        summary = pending_event["summary"]

        save_event(
            session_id=session_context["session_id"],
            operator_id=session_context["operator_id"],
            operator_name=session_context["operator_name"],
            machine_id=session_context["machine_id"],
            engine_type=engine_type,
            event_type=pending_event["event_type"],
            ear=pending_event["ear"],
            closed_duration=summary["duration"],
            risk_score=risk_score,
            risk_level=summary["risk_level"],
            peak_risk_score=summary["peak_risk_score"],
            video_file=replay_clip_path,
            snapshot_file=pending_event["snapshot_path"],
            start_time=summary["start_time"],
            end_time=summary["end_time"],
            duration=summary["duration"],
            explanation=pending_event["explanation"]
        )

        video_buffer.stop_post_event_capture()