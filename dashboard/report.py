import pandas as pd

df = pd.read_csv("../data/network_data.csv")

print("===== Network Report =====")

print(df.describe())