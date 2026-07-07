from collections import defaultdict, Counter
import math


class BehavioralForecastingEngine:
    """
    Predicts future SOM behavioral states using transition frequencies.

    Inputs:
    - SOM mapped sequence data
    - Current SOM node
    - Risk/behavior labels if available

    Outputs:
    - Next node prediction
    - Confidence
    - Most likely path
    - Risk escalation probability
    """

    def __init__(self, mapped_sequences):
        self.mapped_sequences = mapped_sequences
        self.transition_counts = defaultdict(Counter)
        self.transition_probabilities = defaultdict(dict)

        self._build_transition_model()

    def _node_key(self, node_x, node_y):
        return f"{node_x},{node_y}"

    def _build_transition_model(self):
        """
        Builds transition frequency and probability model.
        """

        ordered = sorted(
            self.mapped_sequences,
            key=lambda x: x.get("timestamp", "")
        )

        for i in range(len(ordered) - 1):
            current = self._node_key(
                ordered[i]["som_x"],
                ordered[i]["som_y"]
            )

            next_node = self._node_key(
                ordered[i + 1]["som_x"],
                ordered[i + 1]["som_y"]
            )

            self.transition_counts[current][next_node] += 1

        for current_node, transitions in self.transition_counts.items():
            total = sum(transitions.values())

            for next_node, count in transitions.items():
                self.transition_probabilities[current_node][next_node] = (
                    count / total
                )

    def predict_next_node(self, current_x, current_y):
        """
        Predicts the most likely next SOM node.
        """

        current_node = self._node_key(current_x, current_y)

        if current_node not in self.transition_probabilities:
            return {
                "current_node": current_node,
                "predicted_next_node": None,
                "confidence": 0.0,
                "message": "No transition history available for this node."
            }

        transitions = self.transition_probabilities[current_node]

        predicted_node = max(
            transitions,
            key=transitions.get
        )

        confidence = transitions[predicted_node]

        return {
            "current_node": current_node,
            "predicted_next_node": predicted_node,
            "confidence": round(confidence * 100, 2),
            "transition_options": transitions
        }

    def predict_likely_path(self, start_x, start_y, steps=3):
        """
        Predicts the most likely behavioral path.
        """

        path = []
        current_node = self._node_key(start_x, start_y)

        path.append(current_node)

        total_confidence = 1.0

        for _ in range(steps):
            if current_node not in self.transition_probabilities:
                break

            transitions = self.transition_probabilities[current_node]

            next_node = max(
                transitions,
                key=transitions.get
            )

            probability = transitions[next_node]
            total_confidence *= probability

            path.append(next_node)
            current_node = next_node

        return {
            "predicted_path": path,
            "path_confidence": round(total_confidence * 100, 2)
        }

    def estimate_risk_escalation(
        self,
        current_x,
        current_y,
        high_risk_nodes,
        steps=3
    ):
        """
        Estimates probability of reaching a known high-risk node.

        high_risk_nodes example:
        ["5,7", "6,7", "7,7"]
        """

        current_node = self._node_key(current_x, current_y)
        risk_probability = 0.0

        frontier = {
            current_node: 1.0
        }

        for _ in range(steps):
            next_frontier = defaultdict(float)

            for node, probability in frontier.items():
                transitions = self.transition_probabilities.get(node, {})

                for next_node, transition_probability in transitions.items():
                    combined_probability = probability * transition_probability

                    if next_node in high_risk_nodes:
                        risk_probability += combined_probability

                    next_frontier[next_node] += combined_probability

            frontier = next_frontier

        return {
            "current_node": current_node,
            "forecast_steps": steps,
            "risk_escalation_probability": round(
                min(risk_probability, 1.0) * 100,
                2
            )
        }