import matplotlib.pyplot as plt


fp = pd.read_csv
fp_sorted = fp.sort_values("fraud_share_pct", ascending=True)

plt.barh(fp_sorted["fraud_pattern"], fp_sorted["fraud_share_pct"],
         color="crimson")
plt.title("Udio svake vrste prevare (%)")
plt.xlabel("Procenat (%)")
plt.tight_layout()
plt.show()

df_bs = df.rename(columns={
    "account_type":  "tip_racuna",
    "risk_score":    "ocjena_rizika",
    "fraud_count":   "broj_prevara",
    "is_fraudster":  "je_prevarant"
})
print(df_bs.columns)