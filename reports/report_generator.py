import pandas as pd

df = pd.read_csv(
    "../data/network_data.csv"
)

critical = df[
    df["Status"] ==
    "Critical"
]

print(
    "Critical Routers"
)

print(
    critical
)