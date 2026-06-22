import json
import google.generativeai as genai

from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

llm = genai.GenerativeModel("gemini-2.5-flash")

with open(
    "utils/speciality_mapping.json",
    "r"
) as f:
    mapping = json.load(f)


def get_specialty(disease):

    if disease in mapping:
        return mapping[disease]

    prompt = f"""
    Disease:
    {disease}

    Return only the medical specialty.
    """

    response = llm.generate_content(
        prompt
    )

    return response.text.strip()