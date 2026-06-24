import pandas as pd

def recommend_places(budget):

    data = pd.read_csv(
        "data/destinations.csv")

    result = data[
        data["avg_cost"] <= budget
    ]

    return result