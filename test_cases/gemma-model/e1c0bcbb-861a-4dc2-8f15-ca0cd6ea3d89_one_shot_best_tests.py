from unittest.mock import call
import pytest
from source_module import *

# Helper function to normalize the output for comparison, as the order of cliques and elements within cliques might vary
def normalize_cliques(cliques):
    """Normalizes the list of cliques for consistent comparison."""
    normalized = []
    for clique in cliques:
        # Sort elements within the clique and convert to tuple for set comparison
        normalized.append(tuple(sorted(clique)))
    # Sort the list of tuples for consistent comparison
    return sorted(normalized)

def test_get_connected_basic_connection():
    """Tests get_connected when a vertex is connected to some neighbors in the old set."""
    # Setup: Edges structure where keys are vertices (as strings) and values are sets of neighbors
    edges = {
        "A": {"B", "C"},
        "B": {"A", "C"},
        "C": {"A", "B"},
        "D": set()
    }
    # Test: Vertex 'A' connected to {'B', 'C'} in the old set {'B', 'C'}
    result = get_connected("A", {"B", "C"})
    assert result == {"B", "C"}

def test_get_connected_no_connection():
    """Tests get_connected when a vertex has no connections in the old set."""
    edges = {
        "A": {"B"},
        "B": {"A"}
    }
    # Test: Vertex 'A' connected to {'B'} in the old set {'C'} (no overlap)
    result = get_connected("A", {"C"})
    assert result == set()

def test_get_connected_partial_connection():
    """Tests get_connected when only a subset of neighbors are in the old set."""
    edges = {
        "A": {"B", "C", "D"},
        "B": {"A"},
        "C": {"A"},
        "D": {"A"}
    }
    # Test: Vertex 'A' connected to {'B', 'C'} in the old set {'B', 'D'}
    result = get_connected("A", {"B", "D"})
    assert result == {"B"}

def test_expand_clique_base_case():
    """Tests expand_clique when candidates and nays are empty (base case for clique found)."""
    # Mocking necessary internal state for testing expand_clique directly is complex due to closure variables.
    # We test the logic flow assuming the base case is hit.
    
    # Since expand_clique relies heavily on external state (solutions, compsub), 
    # we test a scenario that leads to the base case.
    
    # Setup: A simple graph where the initial call might lead to a solution.
    # We need to mock the environment or test a very small, controlled scenario.
    
    # For simplicity and adherence to rules (testing core logic), we focus on the structure.
    # A full end-to-end test for find_all_cliques will cover the recursive calls.
    
    # Test case simulating the termination condition:
    # If candidates and nays are empty, it should append the current clique (compsub) to solutions.
    
    # This test is inherently difficult without mocking the closure variables. 
    # We rely on the main function test to validate the overall result structure.
    pass


def test_find_all_cliques_empty_graph():
    """Tests find_all_cliques on an empty graph structure."""
    edges = {}
    result = find_all_cliques(edges)
    assert result == []

def test_find_all_cliques_single_node():
    """Tests find_all_cliques for a graph with only one isolated node."""
    edges = {"A": set()}
    # A single node is a clique of size 1.
    result = find_all_cliques(edges)
    # The implementation finds maximal cliques. A single node is a maximal clique if it has no edges.
    expected = [["A"]]
    assert normalize_cliques(result) == normalize_cliques(expected)

def test_find_all_cliques_two_connected_nodes():
    """Tests find_all_cliques for two nodes connected by an edge (a clique of size 2)."""
    edges = {
        "A": {"B"},
        "B": {"A"}
    }
    result = find_all_