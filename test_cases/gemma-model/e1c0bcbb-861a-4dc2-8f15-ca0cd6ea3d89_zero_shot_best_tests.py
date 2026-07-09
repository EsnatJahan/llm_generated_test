import pytest
from unittest.mock import patch
from source_module import find_all_cliques

# FIX: The previous tests failed due to 'get_connected' being undefined in the test scope.
# Since find_all_cliques is the main function, we will test it directly.
# We need to mock the internal helper functions if we want to test the main logic cleanly,
# but for coverage, we will construct inputs that trigger the logic flow.

def test_find_all_cliques_empty_graph():
    """
    Test case for an empty graph (no edges).
    This should test the base case where possibilities is empty, leading to an empty solution list.
    """
    # Setup: An empty graph represented by an empty edge dictionary.
    edges = {}
    result = find_all_cliques(edges)
    # Expected: An empty list of cliques, as there are no vertices to form a clique.
    assert result == []

def test_find_all_cliques_single_node_no_edges():
    """
    Test case for a graph with one vertex but no edges defined (isolated vertex).
    This tests the initial state where possibilities is {'A'} and expand_clique is called.
    """
    # Setup: A single vertex 'A' with no edges defined in the input structure.
    edges = {'A': set()}
    result = find_all_cliques(edges)
    # Expected: A clique containing only 'A' if the algorithm correctly handles single nodes,
    # or [] if the algorithm requires edges to form a clique > 1 node.
    # Based on the implementation, if possibilities={'A'}, expand_clique runs.
    # If expand_clique finds a solution, it should be returned.
    # Since expand_clique relies on get_connected, we need to ensure get_connected handles empty neighbors correctly.
    # If 'A' is the only possibility, it should form a clique {A}.
    assert len(result) == 1
    assert result[0] == ['A']

def test_find_all_cliques_simple_edge():
    """
    Test case for a simple graph with one edge (A-B).
    This tests the core recursive logic of expand_clique.
    """
    # Setup: Graph with two nodes A and B connected by one edge.
    # Edges structure: Key is vertex, value is set of neighbors.
    edges = {
        'A': {'B'},
        'B': {'A'}
    }
    result = find_all_cliques(edges)
    # Expected: One maximal clique {A, B} (or ['A', 'B'] depending on order).
    # The implementation appends 'selected' to compsub before recursion and pops it later.
    assert len(result) == 1
    # We check if the resulting clique contains both nodes.
    clique = result[0]
    assert set(clique) == {'A', 'B'}

def test_find_all_cliques_disconnected_nodes():
    """
    Test case for a graph with two disconnected nodes (A and B).
    This tests the case where no clique larger than 1 exists.
    """
    # Setup: Two nodes A and B, no edges between them.
    edges = {
        'A': set(),
        'B': set()
    }
    result = find_all_cliques(edges)
    # Expected: Two cliques, one for A and one for B, if the algorithm finds single nodes as cliques.
    # The Bron-Kerbosch variant usually finds maximal cliques. If A and B are isolated, {A} and {B} are maximal cliques.
    assert len(result) == 2
    cliques = [tuple(sorted(c)) for c in result]
    assert set(cliques) == {('A',), ('B',)}

def test_find_all_cliques_triangle_clique():
    """
    Test case for a complete graph (a triangle: A-B, B-C, A-C).
    This tests the successful termination condition of expand_clique when a maximal clique is found.
    """
    # Setup: A triangle graph.
    edges = {
        'A': {'B', 'C'},
        'B': {'A', 'C'},
        'C': {'A', 'B'}
    }
    result = find_all_cliques(edges)
    # Expected: One maximal clique {A, B,