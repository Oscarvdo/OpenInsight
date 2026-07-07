from vision.fatigue import analyze_fatigue
from vision.distraction import analyze_distraction
from vision.yawn import analyze_yawn
from vision.no_face import analyze_no_face


class ThresholdEngine:
    """
    Rule-based baseline engine.

    This engine uses thresholds and durations to infer:
    - fatigue
    - distraction
    - yawn
    - no-face

    It is the official baseline for comparison against
    the future Behavioral Inference AI Engine.
    """

    def analyze(self, found, ear, mar, points):
        no_face_status, no_face_duration = analyze_no_face(found)

        result = {
            "fatigue_status": "NORMAL",
            "fatigue_duration": 0.0,

            "distraction_status": "NORMAL",
            "distraction_duration": 0.0,

            "yawn_status": "NORMAL",
            "yawn_duration": 0.0,

            "no_face_status": no_face_status,
            "no_face_duration": no_face_duration
        }

        if found:
            fatigue_status, fatigue_duration = analyze_fatigue(ear)
            distraction_status, distraction_duration = analyze_distraction(points)
            yawn_status, yawn_duration = analyze_yawn(mar, ear)

            result.update({
                "fatigue_status": fatigue_status,
                "fatigue_duration": fatigue_duration,

                "distraction_status": distraction_status,
                "distraction_duration": distraction_duration,

                "yawn_status": yawn_status,
                "yawn_duration": yawn_duration
            })

        return result