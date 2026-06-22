import pickle
import google.generativeai as genai

from config import GEMINI_API_KEY
from utils.symptom_matcher import match_symptom

import pandas as pd
genai.configure(api_key=GEMINI_API_KEY)

llm = genai.GenerativeModel("gemini-2.5-flash")

with open("models/disease_predictor.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/symptom_columns.pkl", "rb") as f:
    symptom_columns = pickle.load(f)


def predict_disease(symptom_text):

    prompt = f"""
    Extract only medical symptoms from:

    {symptom_text}

    Return comma separated symptoms only.
    """

    response = llm.generate_content(prompt)

    extracted = response.text.strip()

    symptom_list = [
        x.strip()
        for x in extracted.split(",")
    ]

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

    input_df = pd.DataFrame(
    [input_vector],
    columns=symptom_columns
)

    prediction = model.predict(input_df)[0]

    reasoning_prompt = f"""
    Symptoms:
    {matched}

    Disease:
    {prediction}

    Explain in 2 lines why this disease
    may match these symptoms.
    """

    reasoning = llm.generate_content(
        reasoning_prompt
    ).text

    return {
        "disease": prediction,
        "matched": matched,
        "reasoning": reasoning
    }