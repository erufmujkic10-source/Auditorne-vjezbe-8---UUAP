import pandas as pd

df = pd.read_csv("account_profiles.csv")

print(df.shape)
print(df.columns)
print(df.head())
print(df.info())

edges = pd.read_csv("network_edges.csv")

print(edges.shape)
print(edges.head())
print(edges.isnull().sum())

edges_clean = edges.dropna()
print(edges_clean.shape)

edges_rings = edges.dropna(subset=["ring_id"])
print(edges_rings.shape)


edges_rings = edges.dropna(subset=["ring_id"])
print(edges_rings["ring_id"].nunique())

print(edges_rings["ring_id"].value_counts().head())

print(edges_rings["shared_type"].value_counts())

edges_filled = edges.fillna({"ring_id": "NEPOZNAT"})
print(edges_filled["ring_id"].value_counts().head(5))

fp = pd.read_csv("fraud_patterns.csv")
print(fp[["fraud_pattern","transaction_count"]])

fp["fraud_pattern"] = fp["fraud_pattern"].replace({
    "card_not_present": "CNP prevara",
    "account_takeover": "Preuzimanje racuna",
    "card_present_stolen": "Ukradena kartica",
    "friendly_fraud": "Lazna reklamacija",
    "atm_fraud": "ATM prevara",
    "money_laundering": "Pranje novca",
    "identity_theft": "Kradja identiteta"
})

print(fp[["fraud_pattern", "transaction_count"]])


tip_prevod = {
    "personal": "Licni",
    "business": "Poslovni",
    "premium": "Premium"
}

df["tip_racuna"] = df["account_type"].map(tip_prevod)
print(df[["account_id","account_type","tip_racuna"]].head())
