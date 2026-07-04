import pandas as pd

df = pd.read_csv("../data/network_data.csv")

while True:
    question = input("Ask: ")

    if question.lower() == "exit":
        break

    elif "critical" in question.lower():
        print(df[df["Status"] == "Critical"])

    elif "healthy" in question.lower():
        print(df[df["Status"] == "Healthy"])

    elif "warning" in question.lower():
        print(df[df["Status"] == "Warning"])

    else:
        print("I understand only: critical, healthy, warning")

    import pandas as pd

df = pd.read_csv(
    "../data/network_data.csv"
)

while True:

    question = input(
        "Ask: "
    )

    question = question.lower()

    if question == "exit":
        break

    elif "critical" in question:
        print(
            df[
                df["Status"] ==
                "Critical"
            ]
        )

    elif "warning" in question:
        print(
            df[
                df["Status"] ==
                "Warning"
            ]
        )

    elif "healthy" in question:
        print(
            df[
                df["Status"] ==
                "Healthy"
            ]
        )

    else:
        print(
            "Question not understood"
        )