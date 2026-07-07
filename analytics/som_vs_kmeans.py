from analytics.cluster_quality import (
    get_cluster_quality_summary
)

from analytics.kmeans_behavior_engine import (
    get_kmeans_behavior_summary
)

from analytics.som_region_validation import (
    get_som_region_validation_summary
)

from analytics.kmeans_region_validation import (
    get_kmeans_region_validation_summary
)


def get_som_vs_kmeans_summary():

    som_metrics = (
        get_cluster_quality_summary()
    )

    kmeans_metrics = (
        get_kmeans_behavior_summary()
    )

    som_regions = (
        get_som_region_validation_summary()
    )

    kmeans_regions = (
        get_kmeans_region_validation_summary()
    )

    som_available = som_metrics.get(
        "available",
        False
    )

    kmeans_available = kmeans_metrics.get(
        "available",
        False
    )

    return {

        "available": (
            som_available and
            kmeans_available
        ),

        "som": som_metrics,

        "kmeans": kmeans_metrics,

        "som_regions": som_regions,

        "kmeans_regions": kmeans_regions,

        "comparison": {

            "som_clusters": som_metrics.get(
                "clusters",
                0
            ),

            "kmeans_clusters": kmeans_metrics.get(
                "n_clusters",
                0
            ),

            "som_silhouette": som_metrics.get(
                "silhouette_score"
            ),

            "kmeans_silhouette": kmeans_metrics.get(
                "silhouette_score"
            ),

            "som_dbi": som_metrics.get(
                "davies_bouldin_index"
            ),

            "kmeans_dbi": kmeans_metrics.get(
                "davies_bouldin_index"
            ),

            "som_ch": som_metrics.get(
                "calinski_harabasz_index"
            ),

            "kmeans_ch": kmeans_metrics.get(
                "calinski_harabasz_index"
            )
        }
    }