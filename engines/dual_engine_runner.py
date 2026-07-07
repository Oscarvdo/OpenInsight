from engines.engine_factory import get_engine


class DualEngineRunner:
    """
    Runs both inference engines over the same input.

    Purpose:
    - Threshold baseline inference
    - Behavioral Inference AI placeholder
    - Future comparative analysis
    """

    def __init__(
        self,
        threshold_engine_type="THRESHOLD_BASELINE",
        behavioral_engine_type="BEHAVIORAL_INFERENCE_AI"
    ):
        self.threshold_engine = get_engine(
            threshold_engine_type
        )

        self.behavioral_engine = get_engine(
            behavioral_engine_type
        )

    def analyze(self, found, ear, mar, points):
        """
        Run both engines on the same frame-level features.
        """

        threshold_result = self.threshold_engine.analyze(
            found=found,
            ear=ear,
            mar=mar,
            points=points
        )

        behavioral_result = self.behavioral_engine.analyze(
            found=found,
            ear=ear,
            mar=mar,
            points=points
        )

        return {
            "threshold": threshold_result,
            "behavioral_ai": behavioral_result
        }