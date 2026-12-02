import matplotlib.pyplot as plt

sample = df.sample(5000, random_state=42)

plt.scatter(sample["risk_score"], sample["fraud_rate"],
            alpha=0.3, s=10, color="steelblue")
plt.title("Risk Score vs Fraud Rate")
plt.xlabel("Risk Score")
plt.ylabel("Fraud Rate")
plt.tight_layout()
plt.show()