import pickle

mpls_network = {
    "R1": ["R2"],
    "R2": ["R1", "R3"],
    "R3": ["R2"]
}

with open("mpls_network.pkl", "wb") as f:
    pickle.dump(mpls_network, f)

print("Topology saved successfully.")