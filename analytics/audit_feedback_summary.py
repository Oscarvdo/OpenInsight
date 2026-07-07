from storage.audit_feedback import (
    get_event_reviews
)


def get_audit_feedback_summary():
    """
    Builds summary statistics for human-reviewed events.
    """

    reviews = get_event_reviews()

    total_reviews = len(
        reviews
    )

    confirmed = 0
    false_positive = 0
    uncertain = 0

    for review in reviews:

        status = review.get(
            "review_status",
            ""
        )

        if status == "confirmed":
            confirmed += 1

        elif status == "false_positive":
            false_positive += 1

        elif status == "uncertain":
            uncertain += 1

    validation_rate = 0

    if total_reviews > 0:
        validation_rate = round(
            (confirmed / total_reviews) * 100,
            2
        )

    false_positive_rate = 0

    if total_reviews > 0:
        false_positive_rate = round(
            (false_positive / total_reviews) * 100,
            2
        )

    return {
        "available": total_reviews > 0,
        "total_reviews": total_reviews,
        "confirmed": confirmed,
        "false_positive": false_positive,
        "uncertain": uncertain,
        "validation_rate": validation_rate,
        "false_positive_rate": false_positive_rate,
        "recent_reviews": reviews[:10]
    }