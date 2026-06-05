from rapidfuzz import process


def match_symptom(user_symptom, dataset_symptoms):

    user_symptom = user_symptom.lower().strip()

    match, score, _ = process.extractOne(
        user_symptom,
        dataset_symptoms
    )

    if score >= 70:
        return match

    return None