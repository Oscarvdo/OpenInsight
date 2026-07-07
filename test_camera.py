import cv2
import time

from vision.camera import get_frame
from vision.landmarks import draw_landmarks

from alerts import speak_alert

from storage.database import init_db
from storage.risk_history import init_risk_history_table
from storage.video_buffer import VideoBuffer
from storage.dataset_logger import init_dataset_logger

from storage.sequence_logger import (
    init_sequence_logger,
    save_sequence
)

from recorder import VideoRecorder
from session import get_session_context

from core.session_metrics import SessionMetrics
from core.event_lifecycle import EventLifecycle
from core.temporal_buffer import TemporalBuffer

from core.risk_engine import (
    add_fatigue_event,
    add_distraction_event,
    add_yawn_event,
    get_risk_score,
    get_risk_level
)

from orchestrators.event_orchestrator import EventOrchestrator
from engines.dual_engine_runner import DualEngineRunner
from rendering.hud_renderer import HUDRenderer

from services.replay_service import ReplayService
from services.telemetry_service import TelemetryService
from services.event_service import EventService

from config import (
    ALERT_COOLDOWN,
    EVENT_FATIGUE,
    EVENT_DISTRACTION,
    EVENT_YAWN,
    EVENT_NO_FACE,
    ENGINE_THRESHOLD
)


init_db()
init_risk_history_table()
init_dataset_logger()
init_sequence_logger()

session_context = get_session_context()

dual_engine_runner = DualEngineRunner()
event_orchestrator = EventOrchestrator()
hud_renderer = HUDRenderer()
replay_service = ReplayService()
telemetry_service = TelemetryService(sample_interval=1.0)

recorder = VideoRecorder()
video_buffer = VideoBuffer(buffer_seconds=15)
session_metrics = SessionMetrics()

temporal_buffer = TemporalBuffer(
    max_seconds=60,
    sample_rate=1.0
)

event_service = EventService(
    alert_cooldown=ALERT_COOLDOWN,
    replay_service=replay_service,
    event_orchestrator=event_orchestrator,
    session_metrics=session_metrics
)

pending_replay_export = None
last_temporal_sample_time = 0
last_sequence_save_time = 0

SEQUENCE_SAVE_INTERVAL = 30

fatigue_lifecycle = EventLifecycle(EVENT_FATIGUE)
distraction_lifecycle = EventLifecycle(EVENT_DISTRACTION)
yawn_lifecycle = EventLifecycle(EVENT_YAWN)
no_face_lifecycle = EventLifecycle(EVENT_NO_FACE)


def get_sequence_label(
    fatigue_state,
    distraction_state,
    yawn_state,
    no_face_state,
    risk_level
):
    if fatigue_state == EVENT_FATIGUE:
        return "FATIGUE"

    if distraction_state == EVENT_DISTRACTION:
        return "DISTRACTION"

    if yawn_state == EVENT_YAWN:
        return "YAWN"

    if no_face_state == EVENT_NO_FACE:
        return "NO_FACE"

    if risk_level in ["HIGH", "CRITICAL"]:
        return "HIGH_RISK"

    return "NORMAL"


while True:

    frame = get_frame()

    if frame is None:
        break

    frame, found, ear, points, mar = draw_landmarks(frame)

    dual_result = dual_engine_runner.analyze(
        found=found,
        ear=ear,
        mar=mar,
        points=points
    )

    threshold_result = dual_result["threshold"]
    behavioral_result = dual_result["behavioral_ai"]

    status = threshold_result["fatigue_status"]
    closed_duration = threshold_result["fatigue_duration"]

    distraction_status = threshold_result["distraction_status"]
    distraction_duration = threshold_result["distraction_duration"]

    yawn_status = threshold_result["yawn_status"]

    no_face_status = threshold_result["no_face_status"]
    no_face_duration = threshold_result["no_face_duration"]

    behavioral_anomaly_score = behavioral_result.get(
        "behavioral_anomaly_score",
        0.0
    )

    risk_score = get_risk_score()
    risk_level = get_risk_level()

    session_metrics.update_risk(risk_score)

    color = (0, 255, 0)
    distraction_color = (255, 255, 0)
    yawn_color = (0, 200, 255)

    if found:

        if status == "EYES CLOSED":
            color = (0, 255, 255)

        if status == EVENT_FATIGUE:

            color = (0, 0, 255)

            if event_service.should_alert():
                speak_alert("Fatigue event detected")

            event_service.process_active_event(
                event_type=EVENT_FATIGUE,
                lifecycle=fatigue_lifecycle,
                risk_score=risk_score,
                risk_level=risk_level,
                add_risk_callback=add_fatigue_event
            )

            hud_renderer.draw_fatigue_alert(
                frame=frame,
                color=color
            )

        else:

            pending_event = event_service.process_inactive_event(
                event_type=EVENT_FATIGUE,
                lifecycle=fatigue_lifecycle,
                video_buffer=video_buffer,
                frame=frame,
                ear=ear,
                explanation_builder=lambda summary: (
                    f"Fatigue alert triggered because eye closure "
                    f"persisted for {summary['duration']:.2f} seconds."
                )
            )

            if pending_event:
                pending_replay_export = pending_event

        if distraction_status == EVENT_DISTRACTION:

            distraction_color = (255, 0, 255)

            if event_service.should_alert():
                speak_alert("Distraction event detected")

            event_service.process_active_event(
                event_type=EVENT_DISTRACTION,
                lifecycle=distraction_lifecycle,
                risk_score=risk_score,
                risk_level=risk_level,
                add_risk_callback=add_distraction_event
            )

            hud_renderer.draw_distraction_alert(
                frame=frame,
                distraction_color=distraction_color
            )

        else:

            pending_event = event_service.process_inactive_event(
                event_type=EVENT_DISTRACTION,
                lifecycle=distraction_lifecycle,
                video_buffer=video_buffer,
                frame=frame,
                ear=ear,
                explanation_builder=lambda summary: (
                    f"Distraction alert triggered because operator "
                    f"attention deviated from forward view for "
                    f"{summary['duration']:.2f} seconds."
                )
            )

            if pending_event:
                pending_replay_export = pending_event

        if yawn_status == EVENT_YAWN:

            yawn_color = (0, 140, 255)

            if event_service.should_alert():
                speak_alert("Yawn event detected")

            event_service.process_active_event(
                event_type=EVENT_YAWN,
                lifecycle=yawn_lifecycle,
                risk_score=risk_score,
                risk_level=risk_level,
                add_risk_callback=add_yawn_event
            )

            hud_renderer.draw_yawn_alert(
                frame=frame,
                yawn_color=yawn_color
            )

        else:

            pending_event = event_service.process_inactive_event(
                event_type=EVENT_YAWN,
                lifecycle=yawn_lifecycle,
                video_buffer=video_buffer,
                frame=frame,
                ear=ear,
                explanation_builder=lambda summary: (
                    f"Yawn event detected because prolonged mouth opening "
                    f"and fatigue-related facial behavior persisted for "
                    f"{summary['duration']:.2f} seconds."
                )
            )

            if pending_event:
                pending_replay_export = pending_event

        pending_event = event_service.process_inactive_event(
            event_type=EVENT_NO_FACE,
            lifecycle=no_face_lifecycle,
            video_buffer=video_buffer,
            frame=frame,
            ear=ear,
            explanation_builder=lambda summary: (
                f"Operator face visibility was restored after being lost "
                f"for {summary['duration']:.2f} seconds."
            )
        )

        if pending_event:
            pending_replay_export = pending_event

        hud_renderer.draw_face_status(
            frame=frame,
            operator_id=session_context["operator_id"],
            ear=ear,
            mar=mar,
            fatigue_status=status,
            closed_duration=closed_duration,
            distraction_status=distraction_status,
            distraction_duration=distraction_duration,
            yawn_status=yawn_status,
            color=color,
            distraction_color=distraction_color,
            yawn_color=yawn_color
        )

    else:

        hud_renderer.draw_no_face(
            frame=frame,
            no_face_duration=no_face_duration
        )

        if no_face_status == EVENT_NO_FACE:

            if event_service.should_alert():
                speak_alert("No face detected")

            event_service.process_active_event(
                event_type=EVENT_NO_FACE,
                lifecycle=no_face_lifecycle,
                risk_score=risk_score,
                risk_level=risk_level,
                add_risk_callback=add_distraction_event
            )

            hud_renderer.draw_no_face_alert(frame)

        else:

            pending_event = event_service.process_inactive_event(
                event_type=EVENT_NO_FACE,
                lifecycle=no_face_lifecycle,
                video_buffer=video_buffer,
                frame=frame,
                ear=0,
                explanation_builder=lambda summary: (
                    f"Operator face visibility was lost for "
                    f"{summary['duration']:.2f} seconds."
                )
            )

            if pending_event:
                pending_replay_export = pending_event

    telemetry_service.record_all(
        session_context=session_context,
        engine_type=ENGINE_THRESHOLD,
        found=found,
        ear=ear,
        mar=mar,
        risk_score=risk_score,
        risk_level=risk_level,
        fatigue_state=status,
        distraction_state=distraction_status,
        yawn_state=yawn_status,
        no_face_state=no_face_status
    )

    current_time = time.time()

    if current_time - last_temporal_sample_time >= 1.0:

        temporal_buffer.add_sample(
            ear=ear if found else 0.0,
            mar=mar if found else 0.0,
            risk_score=risk_score,
            risk_level=risk_level,
            fatigue_state=status if found else "NO FACE",
            distraction_state=(
                distraction_status
                if found
                else "NO FACE"
            ),
            yawn_state=(
                yawn_status
                if found
                else "NO FACE"
            ),
            no_face_state=no_face_status,
            engine_type=ENGINE_THRESHOLD
        )

        last_temporal_sample_time = current_time

    if current_time - last_sequence_save_time >= SEQUENCE_SAVE_INTERVAL:

        sequence_label = get_sequence_label(
            fatigue_state=status,
            distraction_state=distraction_status,
            yawn_state=yawn_status,
            no_face_state=no_face_status,
            risk_level=risk_level
        )

        if temporal_buffer.is_ready(30):

            save_sequence(
                sequence=temporal_buffer.get_30s_sequence(),
                session_context=session_context,
                engine_type=ENGINE_THRESHOLD,
                window_seconds=30,
                label=sequence_label
            )

        if temporal_buffer.is_ready(60):

            save_sequence(
                sequence=temporal_buffer.get_60s_sequence(),
                session_context=session_context,
                engine_type=ENGINE_THRESHOLD,
                window_seconds=60,
                label=sequence_label
            )

        last_sequence_save_time = current_time

    hud_renderer.draw_session_info(
        frame=frame,
        risk_score=risk_score,
        risk_level=risk_level,
        total_events=session_metrics.total_events,
        peak_risk=session_metrics.peak_risk_score,
        average_risk=session_metrics.get_average_risk(),
        behavioral_anomaly_score=behavioral_anomaly_score
    )

    recorder.write_frame(frame)
    video_buffer.add_frame(frame)

    if pending_replay_export:

        if video_buffer.post_event_capture_complete():

            pending_replay_export = replay_service.finalize_event(
                pending_event=pending_replay_export,
                video_buffer=video_buffer,
                session_context=session_context,
                risk_score=get_risk_score(),
                engine_type=ENGINE_THRESHOLD
            )

    cv2.imshow(
        "Fatigue Monitoring System",
        frame
    )

    if cv2.waitKey(1) == ord("q"):
        break


recorder.release()
cv2.destroyAllWindows()