import random
import sys
from time import time

GRAPH = dict[str, list[str]]
sys.setrecursionlimit(10000)


def prepost(graph: GRAPH) -> list[dict[str, list[int]]]:
    """
    Return a list of DFS trees.
    Each tree is a dict mapping each node label to a list of [pre, post] order numbers.
    The graph should be searched in order of the keys in the dictionary.
    """
    # Track which nodes have been visited across all DFS trees
    # Using a set provides O(1) lookup time for membership testing
    visited = set()

    # Store the list of DFS trees (one tree per connected component)
    # Each tree is a dictionary mapping node -> [pre_order, post_order]
    trees = []

    # Use a list to hold the counter so it can be modified within nested function
    # This allows the counter to persist across recursive calls
    # Both pre-order and post-order share the same counter sequence
    counter = [0]

    # Nested DFS function that recursively explores the graph
    # Parameters:
    #   - node: current node being visited
    #   - tree: dictionary storing pre/post numbers for current DFS tree
    def dfs(node: str, tree: dict[str, list[int]]):
        # Mark node as visited to avoid revisiting in future DFS calls
        visited.add(node)

        # Assign pre-order number (incremented before exploring children)
        # Pre-order: number assigned when first visiting a node
        counter[0] += 1
        tree[node] = [counter[0], -1]  # -1 is placeholder for post-order

        # Explore all neighbors of current node
        if node in graph:
            # Sort neighbors alphabetically to ensure deterministic traversal order
            # This is required for consistent test results
            for neighbor in sorted(graph[node]):
                # Only visit unvisited neighbors (tree edges)
                if neighbor not in visited:
                    dfs(neighbor, tree)

        # Assign post-order number (incremented after exploring all children)
        # Post-order: number assigned when backtracking from a node
        counter[0] += 1
        tree[node][1] = counter[0]

    # Iterate through all nodes in sorted order to handle disconnected components
    # Sorting ensures deterministic order for starting new DFS trees
    for node in sorted(graph.keys()):
        # Start a new DFS tree if node hasn't been visited
        if node not in visited:
            tree = {}  # Create new tree dictionary for this component
            dfs(node, tree)  # Perform DFS from this starting node
            trees.append(tree)  # Add completed tree to results

    return trees


def find_sccs(graph: GRAPH) -> list[set[str]]:
    """
    Return a list of the strongly connected components in the graph.
    The list should be returned in order of sink-to-source
    """
    return []




def classify_edges(graph: GRAPH, trees: list[dict[str, list[int]]]) -> dict[str, set[tuple[str, str]]]:
    """
    Return a dictionary containing sets of each class of edges
    """
    classification = {
        'tree/forward': set(),
        'back': set(),
        'cross': set()
    }

    return classification


