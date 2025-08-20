import matplotlib.pyplot as plt
import pandas as pd

# Quarterly data
data = {
    "Quarter": ["Q1", "Q2", "Q3", "Q4"],
    "Inventory_Turnover": [5.1, 7.18, 5.51, 11.82]
}

df = pd.DataFrame(data)
industry_target = 8
average_turnover = df["Inventory_Turnover"].mean()

print("Average Inventory Turnover:", round(average_turnover, 2))

# Plot trend
plt.figure(figsize=(8, 5))
plt.plot(df["Quarter"], df["Inventory_Turnover"], marker="o", label="Company")
plt.axhline(y=industry_target, color="r", linestyle="--", label="Industry Target (8)")
plt.title("Quarterly Inventory Turnover vs Industry Benchmark")
plt.xlabel("Quarter")
plt.ylabel("Inventory Turnover Ratio")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("inventory_turnover_trend.png")
plt.show()
