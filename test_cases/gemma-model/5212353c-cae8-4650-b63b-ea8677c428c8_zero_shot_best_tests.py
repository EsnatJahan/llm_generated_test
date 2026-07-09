import pytest
from source_module import kruskal

def test_kruskal_basic_case_from_doctest():
    """
    Tests kruskal with a simple set of edges based on the first doctest example.
    """
    num_nodes = 4
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1)]
    expected = [(2, 3, 1), (0, 1, 3), (1, 2, 5)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_case_with_multiple_cycles():
    """
    Tests kruskal with edges that form cycles, based on the second doctest example.
    """
    num_nodes = 4
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1), (0, 2, 1), (0, 3, 2)]
    expected = [(2, 3, 1), (0, 2, 1), (0, 1, 3)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_case_with_many_edges_and_complex_cycle():
    """
    Tests kruskal with a larger set of edges, based on the third doctest example.
    Note: The third doctest input is slightly malformed in the prompt, we reconstruct
    the expected result based on the provided sequence of edges implied by the doctest.
    """
    num_nodes = 4
    # Reconstructing the edges based on the structure implied by the doctest:
    # [(0, 1, 3), (1, 2, 5), (2, 3, 1), (0, 2, 1), (0, 3, 2), (2, 1, 1)]
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1), (0, 2, 1), (0, 3, 2), (2, 1, 1)]
    # Expected result from doctest: [(2, 3, 1), (0, 2, 1), (2, 1, 1)]
    expected = [(2, 3, 1), (0, 2, 1), (2, 1, 1)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_disconnected_graph_or_sparse_edges():
    """
    Tests kruskal on a graph where not all nodes are connected by the provided edges.
    """
    num_nodes = 5
    # Edges only connect nodes 0, 1, 2. Nodes 3 and 4 are isolated.
    edges = [(0, 1, 10), (1, 2, 20)]
    expected = [(0, 1, 10), (1, 2, 20)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_no_edges():
    """
    Tests kruskal when the list of edges is empty.
    """
    num_nodes = 3
    edges = []
    expected = []
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_all_edges_are_selected():
    """
    Tests a case where all provided edges are necessary for the MST (e.g., a line graph).
    """
    num_nodes = 3
    edges = [(0, 1, 1), (1, 2, 1)]
    expected = [(0, 1, 1), (1, 2, 1)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_duplicate_edges_with_different_weights():
    """
    Tests kruskal when duplicate edges exist, ensuring only the cheapest one (or one that connects components) is chosen.
    Since the sorting is by weight, duplicates are handled by the DSU structure.
    """
    num_nodes = 3
    # Edge (0, 1, 10) and (0