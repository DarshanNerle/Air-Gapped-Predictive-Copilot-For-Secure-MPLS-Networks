import joblib
import pandas as pd

model = joblib.load(
    "../ml_model/network_model.pkl"
)

encoder = joblib.load(
    "../ml_model/label_encoder.pkl"
)

while True:

    cpu = int(
        input("CPU: ")
    )

    memory = int(
        input("Memory: ")
    )

    latency = int(
        input("Latency: ")
    )

    packet = int(
        input("Packet Loss: ")
    )

    data = pd.DataFrame(
        [[
            cpu,
            memory,
            latency,
            packet
        ]],
        columns=[
            "CPU",
            "Memory",
            "Latency",
            "PacketLoss"
        ]
    )

    prediction = model.predict(
        data
    )

    result = (
        encoder
        .inverse_transform(
            prediction
        )
    )

    print(
        "Prediction:",
        result[0]
    )

    import joblib
import pandas as pd

model = joblib.load(
    "../ml_model/network_model.pkl"
)

encoder = joblib.load(
    "../ml_model/label_encoder.pkl"
)

while True:

    print("\nEnter network values")

    cpu = int(input("CPU (%): "))
    memory = int(input("Memory (%): "))
    latency = int(input("Latency (ms): "))
    packet = int(input("Packet Loss (%): "))

    data = pd.DataFrame(
        [[cpu, memory, latency, packet]],
        columns=[
            "CPU",
            "Memory",
            "Latency",
            "PacketLoss"
        ]
    )

    prediction = model.predict(data)

    result = encoder.inverse_transform(
        prediction
    )

    print(
        "\nPrediction:",
        result[0]
    )

print("\nReason:")

print("CPU:", cpu, "%")
print("Memory:", memory, "%")
print("Latency:", latency, "ms")
print("Packet Loss:", packet, "%")

print("\nRecommendation:")

if cpu > 85:
    print("- High CPU usage detected.")

if latency > 200:
    print("- High latency detected.")

if packet > 10:
    print("- Packet loss detected.")

if cpu <= 85 and latency <= 200 and packet <= 10:
    print("- Network operating normally.")