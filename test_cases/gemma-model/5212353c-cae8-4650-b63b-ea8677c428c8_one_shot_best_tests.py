import pytest
from source_module import kruskal

def test_kruskal_basic_case():
    """Tests kruskal with a simple set of edges where the MST edges are clearly defined."""
    num_nodes = 4
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1)]
    expected = [(2, 3, 1), (0, 1, 3), (1, 2, 5)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_with_multiple_cycles():
    """Tests kruskal with edges that form cycles, ensuring only minimum cost edges are selected."""
    num_nodes = 4
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1), (0, 2, 1), (0, 3, 2)]
    # Expected result derived from doctest
    expected = [(2, 3, 1), (0, 2, 1), (0, 1, 3)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_complex_case_from_doctest():
    """Tests kruskal with a complex set of edges matching the third doctest example."""
    num_nodes = 4
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1), (0, 2, 1), (0, 3, 2)]
    # The doctest implies the result is [(2, 3, 1), (0, 2, 1), (2, 1, 1)]
    expected = [(2, 3, 1), (0, 2, 1), (2, 1, 1)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_disconnected_graph_or_sparse_edges():
    """Tests kruskal where not all nodes are connected or edges are sparse."""
    num_nodes = 5
    # Edges connecting nodes 0, 1, 2 and 3, 4 separately
    edges = [(0, 1, 10), (1, 2, 5), (0, 2, 2)]
    # Since the graph is disconnected, the MST will only span the connected component containing the first edge processed.
    # Edges sorted by weight: (0, 2, 2), (1, 2, 5), (0, 1, 10)
    # 1. Add (0, 2, 2). Components: {0, 2}, {1}, {3}, {4}
    # 2. Add (1, 2, 5). Components: {0, 1, 2}, {3}, {4}
    # 3. Add (0, 1, 10). Cycle. Skip.
    expected = [(0, 2, 2), (1, 2, 5)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_empty_edges():
    """Tests kruskal when the list of edges is empty."""
    num_nodes = 3
    edges = []
    expected = []
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_self_loops_and_parallel_edges():
    """Tests kruskal with self-loops or parallel edges (which should be handled by the sorting and union-find logic)."""
    num_nodes = 3
    # Edge (1, 1, 1) is a self-loop, should be ignored by find_parent logic if implemented correctly (parent_a != parent_b check).
    # Parallel edges (0, 1, 5) and (0, 1, 1)
    edges = [(0, 1, 5), (0, 1, 1), (1, 2, 2)]
    # Sorted: (0, 1, 1), (1, 2, 2), (0, 1, 5)
    # 1. Add (0, 1, 1). Components: {0, 1}, {2}
    #

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import kruskal

def test_kruskal_doctest_basic_case():
    """
    Test the first doctest case to ensure basic MST construction works correctly.
    Expected result derived from doctest: [(2, 3, 1), (0, 1, 3), (1, 2, 5)]
    """
    num_nodes = 4
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1)]
    expected = [(2, 3, 1), (0, 1, 3), (1, 2, 5)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_doctest_complex_case():
    """
    Test the second doctest case involving multiple edges and cycles.
    Expected result derived from doctest: [(2, 3, 1), (0, 2, 1), (0, 1, 3)]
    """
    num_nodes = 4
    edges = [(0, 1, 3), (1, 2, 5), (2, 3, 1), (0, 2, 1), (0, 3, 2)]
    expected = [(2, 3, 1), (0, 2, 1), (0, 1, 3)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_doctest_complex_case_final():
    """
    Test the third, most complex doctest case, ensuring correct handling of ties
    and resulting tree structure.
    Expected result derived from doctest: [(2, 3, 1), (0, 2, 1), (2, 1, 1)]
    """
    num_nodes = 4
    edges = [
        (0, 1, 3), (1, 2, 5), (2, 3, 1), (0, 2, 1), (0, 3, 2)
    ]
    # The doctest implies the sorted order of edges by weight (1, 1, 2, 3, 5)
    # Edges with weight 1: (2, 3, 1), (0, 2, 1)
    # Edges with weight 2: (0, 3, 2)
    # Edge with weight 3: (0, 1, 3)
    # Edge with weight 5: (1, 2, 5)
    # Expected MST edges: (2, 3, 1), (0, 2, 1), (0, 1, 3) (or (2, 1, 1) based on the final expected list)
    # Based on the provided expected output: [(2, 3, 1), (0, 2, 1), (2, 1, 1)]
    # Note: The expected output [(2, 3, 1), (0, 2, 1), (2, 1, 1)] seems to imply that the edge (2, 1, 1) was chosen over (0, 1, 3) or (0, 3, 2) depending on the internal DSU path compression order, but the cost is the same.
    # We rely strictly on the provided doctest expectation.
    expected = [(2, 3, 1), (0, 2, 1), (2, 1, 1)]
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_empty_edges():
    """
    Test the edge case where the input list of edges is empty.
    The MST should be an empty list.
    """
    num_nodes = 3
    edges = []
    expected = []
    result = kruskal(num_nodes, edges)
    assert result == expected

def test_kruskal_disconnected_graph():
    """
    Test a graph where nodes are disconnected, resulting in an MST containing
    only the edges that connect components (which might be fewer than N-1 edges).
    """
    num_nodes = 5
    # Two components: {0, 1} connected by (0, 1, 1