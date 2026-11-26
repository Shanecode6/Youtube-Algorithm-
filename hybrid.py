def rank_videos(videos, preferences, alpha=0.5):
    """Rank a DataFrame with category and normalized predicted_performance columns."""
    if not 0 <= alpha <= 1:
        raise ValueError("alpha must be between 0 and 1")
    ranked = videos.copy()
    ranked["interest"] = ranked["category"].map(preferences).fillna(0)
    ranked["score"] = alpha * ranked["predicted_performance"] + (1-alpha) * ranked["interest"]
    return ranked.sort_values("score", ascending=False)
