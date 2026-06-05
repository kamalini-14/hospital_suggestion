import pandas as pd
import pickle
import json

# -------------------------
# Load Model
# -------------------------

with open("models/disease_predictor.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/symptom_columns.pkl", "rb") as f:
    symptom_columns = pickle.load(f)

# -------------------------
# Load Disease-Specialty Mapping
# -------------------------

with open("utils/speciality_mapping.json", "r") as f:
    disease_specialty = json.load(f)

# -------------------------
# Load Hospital Dataset
# -------------------------

hospitals = pd.read_csv("C:\\Users\\kamal\\Downloads\\healthcare\\datasets\\wib-hospitals-all (6).csv")


# -------------------------
# Disease Prediction
# -------------------------

def predict_disease(symptom_list):

    input_vector = [0] * len(symptom_columns)

    for symptom in symptom_list:

        symptom = symptom.strip().lower()

        for i, col in enumerate(symptom_columns):

            if symptom == col.lower():
                input_vector[i] = 1

    prediction = model.predict([input_vector])

    return prediction[0]


# -------------------------
# Specialty Mapping
# -------------------------

def get_specialty(disease):

    return disease_specialty.get(
        disease,
        "General_Medicine"
    )


# -------------------------
# Hospital Search
# -------------------------

def search_hospitals(city, specialty):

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
            by="rating",
            ascending=False
        )

    return result.head(5)


# -------------------------
# Main Program
# -------------------------

print("\n===== AI HEALTHCARE ASSISTANT =====\n")

city = input("Enter your city: ")

symptoms = input(
    "Enter symptoms separated by commas:\n"
)

symptom_list = [
    s.strip()
    for s in symptoms.split(",")
]

# Disease Prediction
disease = predict_disease(symptom_list)

# Specialty
specialty = get_specialty(disease)

# Hospital Recommendation
recommended = search_hospitals(
    city,
    specialty
)

# Output
print("\n==============================")
print("Predicted Disease :", disease)
print("Required Specialty:", specialty)
print("==============================")

print("\nTop Recommended Hospitals:\n")

for index, row in recommended.iterrows():

    print(f"Hospital : {row['name']}")
    print(f"Rating   : {row['rating']}")
    print(f"Address  : {row['address']}")

    print("-" * 40)