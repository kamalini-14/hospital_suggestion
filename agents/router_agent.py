from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from agents.symptom_agent import predict_disease
from agents.specialty_mapper_agent import get_specialty
from agents.hospital_search_agent import search_hospital

from config import GEMINI_API_KEY
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GEMINI_API_KEY
)

router_prompt = PromptTemplate(
    input_variables=["query"],
    template="""
Classify the user request.

Possible labels:

1. SYMPTOM
2. SPECIALIST
3. HOSPITAL

Examples:

Eye irritation and headache → SYMPTOM
Need eye specialist in Coimbatore → SPECIALIST
Best hospital in Chennai → HOSPITAL

User Query:
{query}

Return only label.
"""
)

def process_query(city, query):

    chain = router_prompt | llm

    try:

        route = chain.invoke(
            {"query": query}
        ).content.strip().upper()

    except Exception:

        route = "SYMPTOM"

    print("ROUTE =", route)

    # SYMPTOM FLOW
    if route == "SYMPTOM":

        symptom_list = [
            x.strip()
            for x in query.split(",")
        ]

        prediction = predict_disease(
    symptom_list
)

        disease = prediction["disease"]
        print(type(disease))
        print(disease)
        specialty = get_specialty(
    disease
)

        hospitals = search_hospital(
            city,
            specialty
        )

        return {
            "route": "SYMPTOM",
            "disease": disease,
            "matched": prediction["matched"],
            "reasoning": prediction["reasoning"],
            "specialty": specialty,
    "hospitals": hospitals.to_dict("records")
}
        

    # SPECIALIST FLOW
    elif route == "SPECIALIST":

        specialist_prompt = f"""
Extract medical specialty.

Query:
{query}

Examples:
eye specialist -> Ophthalmology
heart specialist -> Cardiology
skin specialist -> Dermatology

Return only specialty.
"""

        specialty = llm.invoke(
            specialist_prompt
        ).content.strip()

        hospitals = search_hospital(
            city,
            specialty
        )

        return {
            "route": "SPECIALIST",
            "specialty": specialty,
            "hospitals": hospitals.to_dict("records")
        }

    # HOSPITAL FLOW
    else:

        hospitals = search_hospital(
            city,
            "General_Medicine"
        )

        return {
            "route": "HOSPITAL",
            "hospitals": hospitals.to_dict("records")
        }