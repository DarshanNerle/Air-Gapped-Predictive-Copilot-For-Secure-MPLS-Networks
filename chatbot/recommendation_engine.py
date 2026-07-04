from dashboard.app import cpu
from dashboard.app import packet
from dashboard.app import latency
def recommend(cpu, latency, packet):

    if cpu > 85:
        return "High CPU. Check routing process."

    elif latency > 200:
        return "High latency. Investigate MPLS congestion."

    elif packet > 10:
        return "Packet loss detected. Check interfaces."

    else:
        return "Network operating normally."

from recommendation_engine import recommend

print(
    recommend(
        cpu,
        latency,
        packet
    )
)

def recommend(cpu, latency, packet):

    recommendations = []

    if cpu > 85:
        recommendations.append(
            "High CPU. Check routing processes."
        )

    if latency > 200:
        recommendations.append(
            "High latency. Investigate MPLS congestion."
        )

    if packet > 10:
        recommendations.append(
            "Packet loss detected. Check interfaces."
        )

    if not recommendations:
        recommendations.append(
            "Network operating normally."
        )

    return recommendations