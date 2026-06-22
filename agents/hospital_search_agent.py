import pandas as pd
import google.generativeai as genai

from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

llm = genai.GenerativeModel("gemini-2.5-flash")

hospitals = pd.read_csv(
    r"C:\Users\kamal\Downloads\healthcare\datasets\wib-hospitals-all (6).csv"
)


def search_hospital(city, specialty):

    city_df = hospitals[
        hospitals["city"].str.lower()
        == city.lower()
    ]

    result = city_df[
        city_df["specialties"]
        .str.contains(
            specialty,
            case=False,
            na=False
        )
    ]

    if len(result) == 0:

        result = city_df.sort_values(
            "rating",
            ascending=False
        ).head(5)

    else:

        result = result.sort_values(
            "rating",
            ascending=False
        ).head(5)

    return result