import streamlit as st
import pandas as pd
import joblib
from streamlit_autorefresh import st_autorefresh

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="ISRO Mission Control",
    layout="wide"
)

# Refresh every 5 seconds
st_autorefresh(
    interval=5000,
    key="refresh"
)

# -----------------------------
# Title
# -----------------------------
st.title("🚀 ISRO Air-Gapped Predictive Copilot")

st.write(
    "Offline AI Monitoring for Secure MPLS Networks"
)

# -----------------------------
# Read Network Data
# -----------------------------
df = pd.read_csv(
    "../data/network_data.csv"
)

# -----------------------------
# Status Counters
# -----------------------------
healthy = len(
    df[df["Status"] == "Healthy"]
)

warning = len(
    df[df["Status"] == "Warning"]
)

critical = len(
    df[df["Status"] == "Critical"]
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🟢 Healthy Routers",
        healthy
    )

with col2:
    st.metric(
        "🟡 Warning Routers",
        warning
    )

with col3:
    st.metric(
        "🔴 Critical Routers",
        critical
    )

# -----------------------------
# Network Table
# -----------------------------
st.subheader("Network Telemetry")

st.dataframe(df)

# -----------------------------
# Graphs
# -----------------------------
st.subheader("CPU Usage")
st.bar_chart(
    df.set_index("Router")["CPU"]
)

st.subheader("Latency")
st.bar_chart(
    df.set_index("Router")["Latency"]
)

st.subheader("Packet Loss")
st.bar_chart(
    df.set_index("Router")["PacketLoss"]
)

# -----------------------------
# Live Alerts
# -----------------------------
st.subheader("Live Alerts")

for _, row in df.iterrows():

    if row["Status"] == "Critical":
        st.error(
            f"🔴 {row['Router']} is Critical"
        )

    elif row["Status"] == "Warning":
        st.warning(
            f"🟡 {row['Router']} is Warning"
        )

    else:
        st.success(
            f"🟢 {row['Router']} is Healthy"
        )

# -----------------------------
# Show Critical Routers
# -----------------------------
critical_df = df[
    df["Status"] == "Critical"
]

if len(critical_df) > 0:
    st.error(
        "Critical Routers Detected"
    )
    st.dataframe(
        critical_df
    )

# -----------------------------
# Topology Image
# -----------------------------
st.subheader(
    "MPLS Network Topology"
)

st.image(
    "topology.png"
)

# -----------------------------
# AI Prediction Section
# -----------------------------
model = joblib.load(
    "../ml_model/network_model.pkl"
)

encoder = joblib.load(
    "../ml_model/label_encoder.pkl"
)

st.subheader(
    "Predict Network Status"
)

cpu = st.slider(
    "CPU",
    0,
    100,
    50
)

memory = st.slider(
    "Memory",
    0,
    100,
    50
)

latency = st.slider(
    "Latency",
    0,
    500,
    50
)

packet = st.slider(
    "Packet Loss",
    0,
    100,
    0
)

if st.button(
    "Predict"
):

    sample = pd.DataFrame(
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
        sample
    )

    result = encoder.inverse_transform(
        prediction
    )

    st.subheader(
        "Prediction Result"
    )

    if result[0] == "Critical":

        st.error(
            "🔴 Critical"
        )

        st.write(
            "Recommendation:"
        )
        st.write(
            "- Investigate MPLS congestion"
        )
        st.write(
            "- Check router interfaces"
        )
        st.write(
            "- Prepare traffic rerouting"
        )

    elif result[0] == "Warning":

        st.warning(
            "🟡 Warning"
        )

        st.write(
            "Recommendation:"
        )
        st.write(
            "- Monitor CPU and latency"
        )

    else:

        st.success(
            "🟢 Healthy"
        )

        st.write(
            "Recommendation:"
        )
        st.write(
            "- Network operating normally"
        )

# -----------------------------
# Mission Control Footer
# -----------------------------
st.header(
    "Mission Control Center"
)

st.write(
    "Real-time Air-Gapped AI Monitoring for Secure MPLS Networks"
)