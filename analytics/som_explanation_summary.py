from analytics.som_explanation_engine import (
    explain_som_region
)

from analytics.som_region_analytics import (
    get_som_region_summary
)


def get_som_explanation_summary():
    """
    Builds explainable AI summaries for discovered SOM regions.
    Supports both list-based and dictionary-based SOM region summaries.
    """

    som_region_summary = get_som_region_summary()

    if not som_region_summary:
        return {
            "available": False,
            "message": "No SOM regions available for explanation.",
            "explanations": []
        }

    if isinstance(som_region_summary, list):
        regions = som_region_summary

    elif isinstance(som_region_summary, dict):
        regions = som_region_summary.get(
            "regions",
            []
        )

    else:
        regions = []

    if not regions:
        return {
            "available": False,
            "message": "No SOM region data found.",
            "explanations": []
        }

    explanations = []

    for region in regions:

        explanation = explain_som_region(
            region
        )

        explanations.append(
            explanation
        )

    return {
        "available": True,
        "total_explained_regions": len(
            explanations
        ),
        "explanations": explanations
    }