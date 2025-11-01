import pandas as pd
import matplotlib.pyplot as plt

# Load metrics
df = pd.read_csv("results/experiment_1/metrics.csv")

avg = df["response_time"].mean()
p95 = df["response_time"].quantile(0.95)

print(f"📊 Average Response Time: {avg:.2f} min")
print(f"📊 95th Percentile Response Time: {p95:.2f} min")

plt.figure(figsize=(7,4))
plt.hist(df["response_time"], bins=10, edgecolor="black")
plt.title("EMS Response Time Distribution")
plt.xlabel("Response Time (minutes)")
plt.ylabel("Number of Calls")
plt.tight_layout()
plt.savefig("results/experiment_1/plots/response_times.png")
plt.show()