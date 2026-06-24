import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def get_best_model():
    """
    Automatically selects a working Gemini model
    so you never get 404 again.
    """
    models = client.models.list()

    # Try to find best available model
    preferred = [
        "gemini-1.5-pro",
        "gemini-1.5-flash",
        "gemini-pro"
    ]

    available = [m.name.replace("models/", "") for m in models]

    for p in preferred:
        if p in available:
            return p

    # fallback → first available model
    return available[0]


def generate_itinerary(city, days, budget):

    model_name = get_best_model()

    prompt = f"""
    Create a detailed travel plan.

    Destination: {city}
    Days: {days}
    Budget: {budget}

    Include:
    - Day-wise itinerary
    - Food suggestions
    - Budget breakdown
    - Travel tips
    """

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    return response.text