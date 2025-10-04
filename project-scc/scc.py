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
    Uses Kosaraju's algorithm:
    1. Perform DFS on original graph to compute post-order numbers
    2. Create reversed graph (transpose)
    3. Perform DFS on reversed graph in decreasing post-order to find SCCs
    """
    # Step 1: Perform DFS on original graph to get post-order numbers
    # Track visited nodes across all DFS traversals
    visited = set()
    
    # Stack to store nodes in order of completion (post-order)
    # Nodes finished later (higher post-order) are pushed last
    post_order_stack = []
    
    # Helper function for first DFS pass on original graph
    # Computes post-order traversal and pushes to stack
    def dfs_first_pass(node: str):
        # Mark current node as visited
        visited.add(node)
        
        # Visit all neighbors in the original graph
        if node in graph:
            # Sort neighbors for deterministic traversal
            for neighbor in sorted(graph[node]):
                # Recursively visit unvisited neighbors
                if neighbor not in visited:
                    dfs_first_pass(neighbor)
        
        # After exploring all descendants, add node to stack (post-order)
        # This ensures nodes are ordered by finish time
        post_order_stack.append(node)
    
    # Perform first DFS pass on all nodes in sorted order
    # This handles disconnected components
    for node in sorted(graph.keys()):
        if node not in visited:
            dfs_first_pass(node)
    
    # Step 2: Create reversed (transposed) graph
    # In reversed graph, edge (u,v) becomes (v,u)
    # This allows us to find SCCs by traversing in reverse post-order
    reversed_graph = {}
    
    # Initialize reversed graph with all nodes
    for node in graph.keys():
        reversed_graph[node] = []
    
    # Reverse all edges: if u -> v exists, add v -> u to reversed graph
    for node in graph:
        for neighbor in graph[node]:
            # Add reverse edge
            if neighbor not in reversed_graph:
                reversed_graph[neighbor] = []
            reversed_graph[neighbor].append(node)
    
    # Step 3: Perform second DFS pass on reversed graph
    # Process nodes in decreasing post-order (pop from stack)
    # Each DFS tree in this pass is one SCC
    visited.clear()  # Reset visited set for second pass
    sccs = []  # List to store all SCCs
    
    # Helper function for second DFS pass on reversed graph
    # Collects all nodes in current SCC
    def dfs_second_pass(node: str, current_scc: set[str]):
        # Mark node as visited
        visited.add(node)
        # Add node to current SCC
        current_scc.add(node)
        
        # Visit all neighbors in reversed graph
        if node in reversed_graph:
            # Sort for deterministic traversal
            for neighbor in sorted(reversed_graph[node]):
                # Recursively visit unvisited neighbors
                if neighbor not in visited:
                    dfs_second_pass(neighbor, current_scc)
    
    # Process nodes in reverse post-order (highest finish time first)
    # This ensures we process sink SCCs before source SCCs
    while post_order_stack:
        node = post_order_stack.pop()  # Get node with highest remaining post-order
        
        # If not yet visited in second pass, start new SCC
        if node not in visited:
            current_scc = set()  # Create new SCC set
            dfs_second_pass(node, current_scc)  # Collect all nodes in this SCC
            sccs.append(current_scc)  # Add completed SCC to results
    
    return sccs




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


