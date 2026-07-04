import pickle

with open("../ml_model/mpls_network.pkl", "rb") as f:
    network = pickle.load(f)

router = input("Enter critical router: ")

if router in network:
    print("\nAffected Routers:")
    for r in network[router]:
        print("-", r)
else:
    print("Router not found.")