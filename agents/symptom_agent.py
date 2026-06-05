import pickle


with open(
    "models/disease_predictor.pkl",
    "rb"
) as f:

    model = pickle.load(f)

with open(
    "models/symptom_columns.pkl",
    "rb"
) as f:

    symptom_columns = pickle.load(f)
symptom_aliases = {

    "eye irritation": "eye_irritation",
    "eye irritations": "eye_irritation",

    "red eyes": "redness_of_eyes",
    "eye redness": "redness_of_eyes",

    "watering eyes": "watering_from_eyes",
    "watery eyes": "watering_from_eyes",

    "head ache": "headache",
    "head pain": "headache",

    "chest pain": "chest_pain",

    "joint pain": "joint_pain",

    "high fever": "high_fever",

    "stomach pain": "stomach_pain",

    "back pain": "back_pain",

    "neck pain": "neck_pain"
}

from utils.symptom_matcher import match_symptom


def predict_disease(symptom_list):

    input_vector = [0] * len(symptom_columns)

    matched = []

    for symptom in symptom_list:

        best_match = match_symptom(
            symptom,
            symptom_columns
        )

        if best_match:

            idx = symptom_columns.index(best_match)

            input_vector[idx] = 1

            matched.append(best_match)

    print("\nMatched Symptoms:")
    print(matched)

    prediction = model.predict([input_vector])

    return prediction[0]