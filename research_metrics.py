import pandas as pd

df = pd.read_csv("genai_economics_dataset.csv")

# Performance per parameter
df["efficiency_score"] = (
    df["leaderboard_score"] /
    df["parameters_billion"]
)

# Performance per CO2
df["green_score"] = (
    df["leaderboard_score"] /
    (df["co2_cost"] + 1)
)

# Combined benchmark score
df["benchmark_average"] = (
    df["mmlu"] +
    df["gpqa"] +
    df["math"] +
    df["ifeval"]
) / 4

df.to_csv(
    "genai_economics_metrics.csv",
    index=False
)

print(df.head())
print(df.shape)