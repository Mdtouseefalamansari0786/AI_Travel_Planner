import pandas as pd

# Read tab-separated file
df = pd.read_csv(
    "data/travel_cost.csv",
    sep="\t"
)

# Save as proper comma-separated CSV
df.to_csv(
    "data/travel_cost_fixed.csv",
    index=False
)

print("CSV fixed successfully!")
print(df.shape)
print(df.columns.tolist())