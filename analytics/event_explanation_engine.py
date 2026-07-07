def explain_event(event):
    """
    Generates an explainable interpretation for a detected event.

    Expected event input example:
    {
        "event_type": "FATIGUE",
        "ear": 0.18,
        "mar": 0.42,
        "closed_duration": 3.2,
        "look_away_duration": 0.0,
        "no_face_duration": 0.0,
        "risk_score": 84
    }
    """

    event_type = event.get("event_type", "UNKNOWN")

    ear = event.get("ear", 0)
    mar = event.get("mar", 0)
    closed_duration = event.get("closed_duration", 0)
    look_away_duration = event.get("look_away_duration", 0)
    no_face_duration = event.get("no_face_duration", 0)
    risk_score = event.get("risk_score", 0)

    reasons = []

    if event_type == "FATIGUE":

        if ear > 0:
            reasons.append(
                f"Eye Aspect Ratio was {ear}, indicating reduced eye openness."
            )

        if closed_duration >= 2:
            reasons.append(
                f"Eyes remained closed for {closed_duration} seconds."
            )

        if risk_score >= 70:
            reasons.append(
                f"Risk score was elevated at {risk_score}."
            )

    elif event_type == "DISTRACTION":

        if look_away_duration >= 3:
            reasons.append(
                f"Operator looked away for {look_away_duration} seconds."
            )

        if risk_score >= 70:
            reasons.append(
                f"Risk score was elevated at {risk_score}."
            )

    elif event_type == "YAWN":

        if mar > 0:
            reasons.append(
                f"Mouth Aspect Ratio was {mar}, indicating mouth opening behavior."
            )

        if risk_score >= 50:
            reasons.append(
                f"Risk score increased to {risk_score}."
            )

    elif event_type == "NO_FACE":

        if no_face_duration >= 2:
            reasons.append(
                f"No face was detected for {no_face_duration} seconds."
            )

        if risk_score >= 50:
            reasons.append(
                f"Risk score increased to {risk_score}."
            )

    if not reasons:
        reasons.append(
            "This event was generated based on the active monitoring thresholds."
        )

    return {
        "event_type": event_type,
        "risk_score": risk_score,
        "reasons": reasons,
        "summary": (
            f"{event_type} was detected because "
            f"{' '.join(reasons)}"
        )
    }