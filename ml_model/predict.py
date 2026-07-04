import joblib
import pandas as pd

model = joblib.load("network_model.pkl")
encoder = joblib.load("label_encoder.pkl")

new_data = pd.DataFrame(
    [[80, 85, 200, 10]],
    columns=["CPU", "Memory", "Latency", "PacketLoss"]
)

prediction = model.predict(new_data)

status = encoder.inverse_transform(prediction)

print("Predicted Status:", status[0])