import google.generativeai as genai

from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

llm = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(
    city,
    disease,
    specialty,
    hospitals
):

    prompt = f"""
    User City:
    {city}

    Predicted Disease:
    {disease}

    Specialty:
    {specialty}

    Hospitals:
    {hospitals}

    Generate a patient-friendly response.

    Include:

    1. Disease explanation
    2. Why specialist is needed
    3. Precautions
    4. Mention recommended hospitals

    Keep under 120 words.
    """

    response = llm.generate_content(prompt)

    return response.text