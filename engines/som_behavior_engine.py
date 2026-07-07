import pickle
import numpy as np


class SOMBehaviorEngine:
    """
    Self-Organizing Map engine for behavioral risk mapping.

    This engine learns behavioral clusters from temporal
    feature vectors generated from operator monitoring sequences.
    """

    def __init__(
        self,
        map_width=8,
        map_height=8,
        input_dim=17,
        learning_rate=0.5,
        sigma=1.5
    ):
        self.map_width = map_width
        self.map_height = map_height
        self.input_dim = input_dim
        self.learning_rate = learning_rate
        self.sigma = sigma

        self.weights = np.random.rand(
            map_height,
            map_width,
            input_dim
        )

    def find_bmu(self, vector):
        """
        Find Best Matching Unit.
        """

        distances = np.linalg.norm(
            self.weights - vector,
            axis=2
        )

        bmu_index = np.unravel_index(
            np.argmin(distances),
            distances.shape
        )

        return bmu_index

    def train(self, data, epochs=100):

        data = np.array(data)

        for epoch in range(epochs):

            for vector in data:

                bmu_y, bmu_x = self.find_bmu(
                    vector
                )

                for y in range(self.map_height):

                    for x in range(self.map_width):

                        distance_to_bmu = np.linalg.norm(
                            np.array([y, x])
                            - np.array([bmu_y, bmu_x])
                        )

                        influence = np.exp(
                            -distance_to_bmu ** 2
                            / (2 * self.sigma ** 2)
                        )

                        self.weights[y, x] += (
                            self.learning_rate
                            * influence
                            * (vector - self.weights[y, x])
                        )

    def map_vector(self, vector):

        bmu_y, bmu_x = self.find_bmu(
            np.array(vector)
        )

        return {
            "bmu_y": int(bmu_y),
            "bmu_x": int(bmu_x)
        }

    def save(self, file_path):

        with open(file_path, "wb") as file:
            pickle.dump(self, file)

    @staticmethod
    def load(file_path):

        with open(file_path, "rb") as file:
            return pickle.load(file)