import networkx as nx
import os
import pickle as pkl
import pandas as pd
import ast
from itertools import combinations
from tqdm import tqdm


# ==============================
# FileIO Functions
# ==============================
def read_graph(directory, top, file_path=None):
    """Read pickle file containing graph, positions, and labels.

    Args:
        directory (str): The directory containing the pickle file.
        top (str): The name of the topology.
        file_path (str, optional): The full path to the pickle file. Defaults to None.

    Notes:
        If file_path is provided, it will be used directly.
        Otherwise, the function constructs the file path using the directory and topology name.
        The pickle file is expected to be named "Pickle_<top>.pickle".

    Returns:
        tuple: A tuple containing the graph, positions, and labels.
    """
    # Read the pickle file
    if file_path:
        with open(file_path, "rb") as handle:
            f = pkl.load(handle)
    else:
        with open(os.path.join(directory, "Pickle_" + top + ".pickle"), "rb") as handle:
            f = pkl.load(handle)

    # Extract graph, positions, and labels
    G = f[0]
    pos = f[1]
    label = f[2]

    return G, pos, label