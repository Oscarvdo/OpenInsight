import pickle
import numpy as np
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

SOM_MODEL_PATH = (
    BASE_DIR /
    "models" /
    "som_behavior_model.pkl"
)

SOM_VECTORS_PATH = (
    BASE_DIR /
    "dataset" /
    "som_feature_vectors.csv"
)


def load_som_model():
    if not SOM_MODEL_PATH.exists():
        return None

    with open(SOM_MODEL_PATH, "rb") as file:
        return pickle.load(file)


def load_som_vectors():
    if not SOM_VECTORS_PATH.exists():
        return None

    df = pd.read_csv(SOM_VECTORS_PATH)

    numeric_df = df.select_dtypes(
        include=["number"]
    )

    if numeric_df.empty:
        return None

    return numeric_df.values


def get_bmu(som, vector):
    if hasattr(som, "winner"):
        return som.winner(vector)

    if hasattr(som, "map_vector"):
        mapping = som.map_vector(vector)

        return (
            mapping.get("bmu_x"),
            mapping.get("bmu_y")
        )

    raise AttributeError(
        "SOM model does not expose winner() or map_vector()."
    )


def get_som_weights(som):
    if hasattr(som, "get_weights"):
        return som.get_weights()

    if hasattr(som, "weights"):
        return som.weights

    if hasattr(som, "_weights"):
        return som._weights

    if hasattr(som, "som"):
        inner_som = som.som

        if hasattr(inner_som, "get_weights"):
            return inner_som.get_weights()

        if hasattr(inner_som, "weights"):
            return inner_som.weights

        if hasattr(inner_som, "_weights"):
            return inner_som._weights

    return None


def calculate_quantization_error(som, data):
    weights = get_som_weights(som)

    if weights is None:
        return None

    errors = []

    for vector in data:
        bmu = get_bmu(som, vector)
        bmu_weights = weights[bmu]
        distance = np.linalg.norm(vector - bmu_weights)
        errors.append(distance)

    return float(np.mean(errors))


def calculate_topographic_error(som, data):
    weights = get_som_weights(som)

    if weights is None:
        return None

    error_count = 0

    for vector in data:
        distances = np.linalg.norm(
            weights - vector,
            axis=2
        )

        flat_indices = np.argsort(
            distances,
            axis=None
        )

        if len(flat_indices) < 2:
            continue

        bmu_1 = np.unravel_index(
            flat_indices[0],
            distances.shape
        )

        bmu_2 = np.unravel_index(
            flat_indices[1],
            distances.shape
        )

        dx = abs(bmu_1[0] - bmu_2[0])
        dy = abs(bmu_1[1] - bmu_2[1])

        if dx > 1 or dy > 1:
            error_count += 1

    return float(error_count / len(data))


def get_som_validation_summary():
    som = load_som_model()
    data = load_som_vectors()

    if som is None or data is None or len(data) == 0:
        return {
            "available": False,
            "message": "SOM model or SOM feature vectors not available.",
            "quantization_error": None,
            "topographic_error": None,
            "total_vectors": 0,
            "used_nodes": 0,
            "total_nodes": 0,
            "occupancy_ratio": None,
            "occupancy_percentage": None
        }

    mapped_nodes = []

    for vector in data:
        node = get_bmu(som, vector)
        mapped_nodes.append(node)

    unique_nodes = set(mapped_nodes)

    weights = get_som_weights(som)

    if weights is not None:
        total_nodes = int(
            weights.shape[0] * weights.shape[1]
        )
    else:
        total_nodes = 64

    used_nodes = int(
        len(unique_nodes)
    )

    occupancy_ratio = (
        used_nodes / total_nodes
        if total_nodes > 0
        else None
    )

    quantization_error = calculate_quantization_error(
        som,
        data
    )

    topographic_error = calculate_topographic_error(
        som,
        data
    )

    return {
        "available": True,
        "message": "SOM validation metrics calculated successfully.",
        "quantization_error": (
            round(quantization_error, 4)
            if quantization_error is not None
            else None
        ),
        "topographic_error": (
            round(topographic_error, 4)
            if topographic_error is not None
            else None
        ),
        "total_vectors": int(len(data)),
        "used_nodes": used_nodes,
        "total_nodes": total_nodes,
        "occupancy_ratio": (
            round(occupancy_ratio, 4)
            if occupancy_ratio is not None
            else None
        ),
        "occupancy_percentage": (
            round(occupancy_ratio * 100, 2)
            if occupancy_ratio is not None
            else None
        )
    }