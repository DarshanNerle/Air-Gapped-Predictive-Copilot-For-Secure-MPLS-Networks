import pandas as pd
import random
import time
from datetime import datetime

routers = ["R1", "R2", "R3"]

while True:
    data = []

    for router in routers:
        cpu = random.randint(20, 100)
        memory = random.randint(20, 100)
        latency = random.randint(20, 300)
        packet = random.randint(0, 30)

        if cpu > 85 or latency > 200:
            status = "Critical"
        elif cpu > 60 or latency > 100:
            status = "Warning"
        else:
            status = "Healthy"

        data.append([
            datetime.now().strftime("%H:%M:%S"),
            router,
            cpu,
            memory,
            latency,
            packet,
            status
        ])

    df = pd.DataFrame(
        data,
        columns=[
            "Timestamp",
            "Router",
            "CPU",
            "Memory",
            "Latency",
            "PacketLoss",
            "Status"
        ]
    )

    df.to_csv(
        "../data/network_data.csv",
        index=False
    )

    print("Telemetry Updated")

    time.sleep(5)