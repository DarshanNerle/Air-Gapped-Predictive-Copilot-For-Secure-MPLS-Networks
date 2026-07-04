import pickle

with open("mpls_network.pkl", "rb") as f:
    network = pickle.load(f)

print(network)