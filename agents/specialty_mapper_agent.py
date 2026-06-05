import json


with open(
    "utils/speciality_mapping.json",
    "r"
) as f:

    mapping = json.load(f)


def get_specialty(disease):

    return mapping.get(
        disease,
        "General Medicine"
    )