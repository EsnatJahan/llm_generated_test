# no tests generated

# --- New tests from Iteration 2 ---
from collections import defaultdict, deque
import pytest
from unittest.mock import patch
from source_module import is_bipartite_dfs, is_bipartite_bfs

def test_is_bipartite_dfs_basic_true():
    """Test a simple bipartite graph structure."""
    graph = {0: [1, 2], 1: [0, 3], 2: [0, 4]}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_basic_false():
    """Test a graph with an odd cycle (triangle 0-1-2-0)."""
    graph = {0: [1, 2], 1: [0, 3], 2: [0, 1]}
    assert is_bipartite_dfs(graph) is False

def test_is_bipartite_dfs_empty_graph():
    """Test the edge case of an empty graph."""
    graph = {}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_complex_true():
    """Test a larger, complex bipartite graph."""
    graph = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_complex_false():
    """Test a larger graph with an odd cycle."""
    graph = {0: [1, 2, 3], 1: [0, 2], 2: [0, 1, 3], 3: [0, 2]}
    assert is_bipartite_dfs(graph) is False

def test_is_bipartite_dfs_star_like_true():
    """Test a graph with a central node connected to leaves."""
    graph = {0: [4], 1: [], 2: [4], 3: [4], 4: [0, 2, 3]}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_complex_false_with_extra_node():
    """Test a graph that is non-bipartite involving an extra node."""
    graph = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2], 4: [0]}
    assert is_bipartite_dfs(graph) is False

def test_is_bipartite_dfs_non_integer_nodes_true():
    """Test bipartite property with float keys (as per doctest)."""
    graph = {0.9: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_string_nodes_true():
    """Test bipartite property with string keys (as per doctest)."""
    graph = {"a": [1, 3], "b": [0, 2], "c": [1, 3], "d": [0, 2]}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_string_nodes_true_2():
    """Test bipartite property with string keys (second string example)."""
    graph = {0: ["b", "d"], 1: ["a", "c"], 2: ["b", "d"], 3: ["a", "c"]}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_negative_nodes_true():
    """Test bipartite property with negative integer nodes."""
    graph = {-1: [0, 2], 0: [-1, 1], 1: [0, 2], 2: [-1, 1]}
    assert is_bipartite_dfs(graph) is True

def test_is_bipartite_dfs_negative_nodes_false():
    """Test a graph with negative nodes that is not bipartite."""
    graph = {0: [-1, 3], 1: [0, -2]}
    assert is_bipartite_dfs(graph) is False