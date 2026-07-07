from collections import deque
import time


class TemporalBuffer:
    """
    Stores recent behavioral samples as temporal sequences.

    This prepares data for:
    - LSTM
    - temporal transformers
    - anomaly detection
    - behavioral embeddings
    """

    def __init__(self, max_seconds=60, sample_rate=1.0):
        self.max_seconds = max_seconds
        self.sample_rate = sample_rate
        self.max_samples = int(max_seconds * sample_rate)

        self.samples = deque(maxlen=self.max_samples)

    def add_sample(
        self,
        ear,
        mar,
        risk_score,
        risk_level,
        fatigue_state,
        distraction_state,
        yawn_state,
        no_face_state,
        engine_type
    ):
        sample = {
            "timestamp": time.time(),
            "ear": ear,
            "mar": mar,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "fatigue_state": fatigue_state,
            "distraction_state": distraction_state,
            "yawn_state": yawn_state,
            "no_face_state": no_face_state,
            "engine_type": engine_type
        }

        self.samples.append(sample)

    def get_sequence(self, window_seconds):
        sample_count = int(window_seconds * self.sample_rate)

        if sample_count <= 0:
            return []

        return list(self.samples)[-sample_count:]

    def get_30s_sequence(self):
        return self.get_sequence(30)

    def get_60s_sequence(self):
        return self.get_sequence(60)

    def is_ready(self, window_seconds):
        sample_count = int(window_seconds * self.sample_rate)

        return len(self.samples) >= sample_count