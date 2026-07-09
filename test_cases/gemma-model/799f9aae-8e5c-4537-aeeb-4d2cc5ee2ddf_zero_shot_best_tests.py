import pytest
from collections import defaultdict, deque
from source_module import is_bipartite_dfs, is_bipartite_bfs

def test_is_bipartite_dfs_true_cases():
    """Test is_bipartite_dfs with graphs known to be bipartite."""
    # Example 1: {0: [1, 2], 1: [0, 3], 2: [0, 4]} -> True
    graph1 = {0: [1, 2], 1: [0, 3], 2: [0, 4]}
    assert is_bipartite_dfs(graph1) is True

    # Example 3: {} -> True (Empty graph)
    assert is_bipartite_dfs({}) is True

    # Example 4: {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]} -> True (Cycle of length 4)
    graph4 = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    assert is_bipartite_dfs(graph4) is True

    # Example: Bipartite graph with negative/float nodes
    graph_float = {0.9: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    assert is_bipartite_dfs(graph_float) is True

    # Example: Bipartite graph with string nodes
    graph_str = {"a": [1, 3], "b": [0, 2], "c": [1, 3], "d": [0, 2]}
    assert is_bipartite_dfs(graph_str) is True

    # Example: Bipartite graph with negative integer nodes
    graph_neg = {-1: [0, 2], 0: [-1, 1], 1: [0, 2], 2: [-1, 1]}
    assert is_bipartite_dfs(graph_neg) is True

def test_is_bipartite_dfs_false_cases():
    """Test is_bipartite_dfs with graphs known not to be bipartite."""
    # Example 2: {0: [1, 2], 1: [0, 3], 2: [0, 1]} -> False (Triangle 0-1-2)
    graph2 = {0: [1, 2], 1: [0, 3], 2: [0, 1]}
    assert is_bipartite_dfs(graph2) is False

    # Example 5: {0: [1, 2, 3], 1: [0, 2], 2: [0, 1, 3], 3: [0, 2]} -> False (K4 minus one edge, contains odd cycle)
    graph5 = {0: [1, 2, 3], 1: [0, 2], 2: [0, 1, 3], 3: [0, 2]}
    assert is_bipartite_dfs(graph5) is False

    # Example 6: {0: [4], 1: [], 2: [4], 3: [4], 4: [0, 2, 3]} -> True (This is bipartite, checking against known false cases)
    # The documentation lists this as True, so we test it as True.
    graph6 = {0: [4], 1: [], 2: [4], 3: [4], 4: [0, 2, 3]}
    assert is_bipartite_dfs(graph6) is True

    # Example 7: {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2], 4: [0]} -> False (Contains odd cycle)
    graph7 = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2], 4: [0]}
    assert is_bipartite_dfs(graph7) is False

    # Example 8: {7: [1, 3], 1: [0