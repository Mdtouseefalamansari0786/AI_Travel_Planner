import streamlit as st
from utils.gemini_ai import generate_itinerary

st.set_page_config(page_title="AI Travel Planner", page_icon="✈️")

st.title("✈️ AI Travel Planner For Students")

# Inputs
city = st.text_input("Destination")

days = st.number_input("Days", min_value=1, max_value=30, step=1)

budget = st.number_input("Budget", min_value=0, step=500)

# Button
if st.button("Generate Plan"):

    # Validation (IMPORTANT)
    if not city:
        st.error("Please enter a destination city.")
    else:
        with st.spinner("Generating your travel plan... ✈️"):
            try:
                result = generate_itinerary(city, days, budget)
                st.success("Plan Generated Successfully!")
                st.write(result)
            except Exception as e:
                st.error(f"Error: {str(e)}")