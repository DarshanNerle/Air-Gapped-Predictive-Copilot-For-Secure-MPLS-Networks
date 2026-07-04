import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Read CSV
df = pd.read_csv("../data/network_data.csv")

# Convert status to numbers
encoder = LabelEncoder()
df["Status"] = encoder.fit_transform(df["Status"])

# Input features
X = df[["CPU", "Memory", "Latency", "PacketLoss"]]

# Output
y = df["Status"]

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

# Save model
joblib.dump(model, "network_model.pkl")
joblib.dump(encoder, "label_encoder.pkl")

print("Model trained successfully!")