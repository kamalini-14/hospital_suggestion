import pandas as pd

hospitals = pd.read_csv(
    "C:\\Users\\kamal\\Downloads\\healthcare\\datasets\\wib-hospitals-all (6).csv"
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

        return city_df.sort_values(
            "rating",
            ascending=False
        ).head(5)

    return result.sort_values(
        "rating",
        ascending=False
    ).head(5)