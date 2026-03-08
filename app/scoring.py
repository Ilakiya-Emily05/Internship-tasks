def compute_score(features):

    score = 0

    if features["pitch"] > 100:
        score += 30

    if features["energy"] > 0.02:
        score += 40

    if features["pauses"] < 15:
        score += 30

    return min(score, 100)