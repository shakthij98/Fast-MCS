from src.cutsets import minimalcuts
from src.utils import read_graph

def main():
    # Read the graph, positions, and labels from the pickle file
    topo = "Germany_17"
    G, _, _ = read_graph(f"topologies/{topo}", topo)

    # Define source and destination nodes
    src = 0
    dst = 16

    # Get minimal cut sets using the faster method
    cutsets = minimalcuts(G, src, dst)

    # Print the minimal cut sets
    print("Minimal Cut Sets between node {} and node {}:".format(src, dst))
    for cutset in cutsets:
        print(cutset)

if __name__ == "__main__":
    main()