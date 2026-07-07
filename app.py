from flask import (
    Flask,
    render_template,
    request,
    send_from_directory
)

from pathlib import Path

from storage.database import get_filtered_events
from storage.risk_history import get_risk_history

from storage.audit_feedback import (
    save_event_review
)

from core.session_summary import (
    get_dual_engine_summary
)

from analytics.sequence_analytics import (
    get_sequence_summaries
)

from analytics.sequence_chart_data import (
    build_sequence_chart_data
)

from analytics.som_mapping_analytics import (
    get_som_mapping_summary
)

from analytics.som_heatmap_data import (
    build_som_heatmap
)

from analytics.som_region_analytics import (
    get_som_region_summary
)

from analytics.som_explanation_summary import (
    get_som_explanation_summary
)

from analytics.event_explanation_summary import (
    get_event_explanation_summary
)

from analytics.behavior_narrative_summary import (
    get_behavior_narrative_summary
)

from analytics.audit_feedback_summary import (
    get_audit_feedback_summary
)

from analytics.som_grid_data import (
    build_som_grid_data
)

from analytics.som_risk_map import (
    build_som_risk_map
)

from analytics.som_behavior_map import (
    build_som_behavior_map
)

from analytics.behavioral_trajectory_analytics import (
    build_behavioral_trajectory
)

from analytics.behavioral_trajectory_summary import (
    get_behavioral_trajectory_summary
)

from analytics.behavioral_drift_analytics import (
    get_behavioral_drift_summary
)

from analytics.behavioral_drift_map import (
    build_behavioral_drift_map
)

from analytics.behavioral_transition_analytics import (
    build_behavioral_transitions,
    get_transition_summary
)

from analytics.event_prediction_analytics import (
    build_event_prediction_windows,
    get_event_prediction_summary
)

from analytics.event_prediction_summary import (
    get_event_prediction_patterns,
    get_event_prediction_pattern_summary
)

from analytics.behavioral_forecasting_summary import (
    get_behavioral_forecasting_summary
)

from analytics.som_validation import (
    get_som_validation_summary
)

from analytics.cluster_quality import (
    get_cluster_quality_summary
)

from analytics.som_region_validation import (
    get_som_region_validation_summary
)

from analytics.kmeans_region_validation import (
    get_kmeans_region_validation_summary
)

from analytics.som_vs_kmeans import (
    get_som_vs_kmeans_summary
)

from training.export_training_dataset import (
    export_training_dataset
)

from training.export_som_vectors import (
    export_som_vectors
)

from training.train_som_model import (
    train_som_model
)

from training.map_som_sequences import (
    map_som_sequences
)

from training.train_kmeans_model import (
    train_kmeans_model
)

from training.map_kmeans_sequences import (
    map_kmeans_sequences
)

from config import (
    EVENT_FATIGUE,
    EVENT_DISTRACTION,
    EVENT_YAWN,
    EVENT_NO_FACE
)

import subprocess


app = Flask(__name__)

monitoring_process = None


@app.route("/")
def index():

    event_type = request.args.get(
        "event_type"
    )

    start_date = request.args.get(
        "start_date"
    )

    end_date = request.args.get(
        "end_date"
    )

    view = request.args.get(
        "view",
        "feed"
    )

    active_tab = request.args.get(
        "tab",
        "overview"
    )

    overview_events = get_filtered_events()

    events = get_filtered_events(
        event_type=event_type,
        start_date=start_date,
        end_date=end_date
    )

    risk_history = get_risk_history()

    dual_engine_summary = (
        get_dual_engine_summary()
    )

    sequence_summaries = (
        get_sequence_summaries()
    )

    som_mapping_summary = (
        get_som_mapping_summary()
    )

    som_heatmap = (
        build_som_heatmap()
    )

    som_region_summary = (
        get_som_region_summary()
    )

    som_explanation_summary = (
        get_som_explanation_summary()
    )

    event_explanation_summary = (
        get_event_explanation_summary()
    )

    som_grid_data = (
        build_som_grid_data()
    )

    som_risk_map = (
        build_som_risk_map()
    )

    som_behavior_map = (
        build_som_behavior_map()
    )

    behavioral_trajectory = (
        build_behavioral_trajectory()
    )

    behavioral_trajectory_summary = (
        get_behavioral_trajectory_summary()
    )

    behavioral_drift_summary = (
        get_behavioral_drift_summary()
    )

    behavioral_drift_map = (
        build_behavioral_drift_map()
    )

    behavioral_transitions = (
        build_behavioral_transitions()
    )

    transition_summary = (
        get_transition_summary()
    )

    event_prediction_windows = (
        build_event_prediction_windows()
    )

    event_prediction_summary = (
        get_event_prediction_summary()
    )

    event_prediction_patterns = (
        get_event_prediction_patterns()
    )

    event_prediction_pattern_summary = (
        get_event_prediction_pattern_summary()
    )

    behavioral_forecasting_summary = (
        get_behavioral_forecasting_summary()
    )

    behavior_narrative_summary = (
        get_behavior_narrative_summary(
            behavioral_trajectory_summary=behavioral_trajectory_summary,
            behavioral_drift_summary=behavioral_drift_summary,
            transition_summary=transition_summary,
            event_prediction_pattern_summary=event_prediction_pattern_summary
        )
    )

    audit_feedback_summary = (
        get_audit_feedback_summary()
    )

    som_validation_summary = (
        get_som_validation_summary()
    )

    cluster_quality_summary = (
        get_cluster_quality_summary()
    )

    som_region_validation_summary = (
        get_som_region_validation_summary()
    )

    kmeans_region_validation_summary = (
        get_kmeans_region_validation_summary()
    )

    som_vs_kmeans_summary = (
        get_som_vs_kmeans_summary()
    )

    event_types = [
        EVENT_FATIGUE,
        EVENT_DISTRACTION,
        EVENT_YAWN,
        EVENT_NO_FACE
    ]

    return render_template(
        "index.html",

        overview_events=overview_events,

        events=events,

        risk_history=risk_history,

        dual_engine_summary=(
            dual_engine_summary
        ),

        sequence_summaries=(
            sequence_summaries
        ),

        som_mapping_summary=(
            som_mapping_summary
        ),

        som_heatmap=(
            som_heatmap
        ),

        som_region_summary=(
            som_region_summary
        ),

        som_explanation_summary=(
            som_explanation_summary
        ),

        event_explanation_summary=(
            event_explanation_summary
        ),

        behavior_narrative_summary=(
            behavior_narrative_summary
        ),

        audit_feedback_summary=(
            audit_feedback_summary
        ),

        som_grid_data=(
            som_grid_data
        ),

        som_risk_map=(
            som_risk_map
        ),

        som_behavior_map=(
            som_behavior_map
        ),

        behavioral_trajectory=(
            behavioral_trajectory
        ),

        behavioral_trajectory_summary=(
            behavioral_trajectory_summary
        ),

        behavioral_drift_summary=(
            behavioral_drift_summary
        ),

        behavioral_drift_map=(
            behavioral_drift_map
        ),

        behavioral_transitions=(
            behavioral_transitions
        ),

        transition_summary=(
            transition_summary
        ),

        event_prediction_windows=(
            event_prediction_windows
        ),

        event_prediction_summary=(
            event_prediction_summary
        ),

        event_prediction_patterns=(
            event_prediction_patterns
        ),

        event_prediction_pattern_summary=(
            event_prediction_pattern_summary
        ),

        behavioral_forecasting_summary=(
            behavioral_forecasting_summary
        ),

        som_validation_summary=(
            som_validation_summary
        ),

        cluster_quality_summary=(
            cluster_quality_summary
        ),

        som_region_validation_summary=(
            som_region_validation_summary
        ),

        kmeans_region_validation_summary=(
            kmeans_region_validation_summary
        ),

        som_vs_kmeans_summary=(
            som_vs_kmeans_summary
        ),

        event_types=event_types,

        selected_event_type=event_type,

        start_date=start_date,

        end_date=end_date,

        view=view,

        active_tab=active_tab
    )


@app.route(
    "/save-event-review",
    methods=["POST"]
)
def save_event_review_route():

    event_id = request.form.get(
        "event_id"
    )

    review_status = request.form.get(
        "review_status"
    )

    comments = request.form.get(
        "comments",
        ""
    )

    if not event_id or not review_status:

        return (
            "Missing event_id or review_status",
            400
        )

    result = save_event_review(
        event_id=event_id,
        review_status=review_status,
        comments=comments
    )

    return {
        "status": "success",
        "review": result
    }


@app.route(
    "/sequence/<sequence_id>"
)
def sequence_view(sequence_id):

    sequence_folder = Path(
        "dataset/sequences"
    )

    sequence_file = (
        sequence_folder /
        f"{sequence_id}.json"
    )

    chart_data = (
        build_sequence_chart_data(
            sequence_file
        )
    )

    if not chart_data:
        return "Sequence not found", 404

    return render_template(
        "sequence_view.html",
        chart_data=chart_data
    )


@app.route(
    "/export-training-dataset"
)
def export_training_dataset_route():

    output_path = (
        export_training_dataset()
    )

    if output_path is None:

        return (
            "No training dataset could be exported. "
            "Generate behavioral sequences first."
        )

    return (
        f"Training dataset exported successfully: "
        f"{output_path}"
    )


@app.route(
    "/export-som-vectors"
)
def export_som_vectors_route():

    output_path = (
        export_som_vectors()
    )

    if output_path is None:

        return (
            "No SOM feature vectors could be exported. "
            "Generate behavioral sequences first."
        )

    return (
        f"SOM feature vectors exported successfully: "
        f"{output_path}"
    )


@app.route(
    "/train-som-model"
)
def train_som_model_route():

    output_path = (
        train_som_model()
    )

    if output_path is None:

        return (
            "SOM model could not be trained. "
            "Export SOM vectors first."
        )

    return (
        f"SOM model trained successfully: "
        f"{output_path}"
    )


@app.route(
    "/map-som-sequences"
)
def map_som_sequences_route():

    output_path = (
        map_som_sequences()
    )

    if output_path is None:

        return (
            "SOM sequences could not be mapped. "
            "Train the SOM model first."
        )

    return (
        f"SOM sequences mapped successfully: "
        f"{output_path}"
    )


@app.route(
    "/train-kmeans-model"
)
def train_kmeans_model_route():

    try:

        output_path = (
            train_kmeans_model()
        )

    except Exception as error:

        return (
            f"K-Means model could not be trained: {error}"
        )

    if output_path is None:

        return (
            "K-Means model could not be trained. "
            "Export SOM vectors first and make sure there are enough samples."
        )

    return (
        f"K-Means model trained successfully: "
        f"{output_path}"
    )


@app.route(
    "/map-kmeans-sequences"
)
def map_kmeans_sequences_route():

    try:

        output_path = (
            map_kmeans_sequences()
        )

    except Exception as error:

        return (
            f"K-Means sequences could not be mapped: {error}"
        )

    if output_path is None:

        return (
            "K-Means sequences could not be mapped. "
            "Train the K-Means model first."
        )

    return (
        f"K-Means sequences mapped successfully: "
        f"{output_path}"
    )


@app.route(
    "/snapshots/<path:filename>"
)
def snapshots(filename):

    return send_from_directory(
        "snapshots",
        filename
    )


@app.route(
    "/replays/<path:filename>"
)
def replays(filename):

    return send_from_directory(
        "replays",
        filename
    )


@app.route("/start-monitoring")
def start_monitoring():

    global monitoring_process

    if monitoring_process is None:

        monitoring_process = (
            subprocess.Popen(
                ["python", "test_camera.py"]
            )
        )

        return "Monitoring started"

    return "Monitoring already running"


@app.route("/stop-monitoring")
def stop_monitoring():

    global monitoring_process

    if monitoring_process is not None:

        monitoring_process.terminate()

        monitoring_process = None

        return "Monitoring stopped"

    return "Monitoring is not running"


if __name__ == "__main__":

    app.run(debug=True)