from engines.threshold_engine import ThresholdEngine
from engines.behavioral_inference_ai_engine import BehavioralInferenceAIEngine


def get_engine(engine_type):
    """
    Return inference engine instance based on engine_type.
    """

    if engine_type == "THRESHOLD_BASELINE":
        return ThresholdEngine()

    if engine_type == "BEHAVIORAL_INFERENCE_AI":
        return BehavioralInferenceAIEngine()

    raise ValueError(
        f"Unsupported engine type: {engine_type}"
    )