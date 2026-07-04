import pandas as pd

df = pd.read_csv("../data/network_data.csv")

last = df.iloc[-1]

future_cpu = min(last["CPU"] + 15, 100)
future_latency = last["Latency"] + 50

print("Predicted CPU:", future_cpu)
print("Predicted Latency:", future_latency)

import pandas as pd

df = pd.read_csv(
    "../data/network_data.csv"
)

for _, row in df.iterrows():

    future_cpu = min(
        row["CPU"] + 15,
        100
    )

    future_latency = (
        row["Latency"] + 50
    )

    print(
        row["Router"]
    )

    print(
        "Predicted CPU:",
        future_cpu
    )

    print(
        "Predicted Latency:",
        future_latency
    )

future_cpu = min(row["CPU"] + 15, 100)
future_latency = row["Latency"] + 50