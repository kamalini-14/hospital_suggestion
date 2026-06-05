from flask import Flask, render_template, request
import pandas as pd

from agents.symptom_agent import predict_disease
from agents.specialty_mapper_agent import get_specialty

app = Flask(__name__)

hospitals = pd.read_csv(
    "C:\\Users\\kamal\\Downloads\\healthcare\\datasets\\wib-hospitals-all (6).csv"
)


def search_hospital(city, specialty):

    result = hospitals[
        (hospitals["city"].str.lower() == city.lower())
        &
        (
            hospitals["specialties"]
            .str.contains(
                specialty,
                case=False,
                na=False
            )
        )
    ]

    result = result.sort_values(
        by="rating",
        ascending=False
    )

    return result.head(5)


@app.route("/", methods=["GET","POST"])
def home():

    result = None
    city = ""
    symptoms = ""

    if request.method == "POST":

        city = request.form["city"]

        symptoms = request.form["symptoms"]

        symptom_list = [
            x.strip()
            for x in symptoms.split(",")
        ]

        disease = predict_disease(
            symptom_list
        )

        specialty = get_specialty(
            disease
        )

        hospitals_found = search_hospital(
            city,
            specialty
        )

        result = {
            "disease": disease,
            "specialty": specialty,
            "hospitals": hospitals_found.to_dict(
                "records"
            )
        }

    return render_template(
        "index.html",
        result=result,
        city=city,
        symptoms=symptoms
    )


if __name__ == "__main__":
    app.run(debug=True)