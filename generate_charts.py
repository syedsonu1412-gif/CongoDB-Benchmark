import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)

# Read comparison results
df = pd.read_csv("results/comparison.csv")

# Metrics to plot
metrics = [
    "Count Nodes",
    "Point Lookup",
    "1-Hop",
    "2-Hop",
    "3-Hop",
    "Aggregation"
]

for metric in metrics:

    plt.figure(figsize=(8, 5))

    plt.bar(df["Database"], df[metric])

    plt.title(f"{metric} Comparison")
    plt.xlabel("Database")
    plt.ylabel("Latency (ms)")

    plt.tight_layout()

    filename = metric.lower().replace(" ", "_").replace("-", "_")
    plt.savefig(f"charts/{filename}.png")

    plt.close()

print("✅ Charts generated successfully!")