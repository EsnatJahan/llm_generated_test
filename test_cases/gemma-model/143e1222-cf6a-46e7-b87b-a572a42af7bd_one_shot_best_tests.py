import pytest
from source_module import dfs, connected_components

def test_dfs_graph_1_start_at_0():
    """Tests dfs on test_graph_1 starting from vertex 0."""
    test_graph_1 = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1], 4: [5, 6], 5: [4, 6], 6: [4, 5]}
    visited = [False] * 7
    expected = [0, 1, 3, 2]
    assert dfs(test_graph_1, 0, visited) == expected
    assert visited[0] is True
    assert visited[1] is True
    assert visited[3] is True
    assert visited[2] is True

def test_dfs_graph_2_start_at_0():
    """Tests dfs on test_graph_2 starting from vertex 0."""
    test_graph_2 = {0: [1, 2, 3], 1: [0, 3], 2: [0], 3: [0, 1], 4: [], 5: []}
    visited = [False] * 6
    expected = [0, 1, 3, 2]
    assert dfs(test_graph_2, 0, visited) == expected
    assert visited[0] is True
    assert visited[1] is True
    assert visited[3] is True
    assert visited[2] is True

def test_dfs_graph_1_start_at_4():
    """Tests dfs on test_graph_1 starting from vertex 4 (to test second component)."""
    test_graph_1 = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1], 4: [5, 6], 5: [4, 6], 6: [4, 5]}
    visited = [False] * 7
    # Expected path starting at 4: [4, 5, 6] (order depends on neighbor iteration, but should contain these three)
    # Based on the implementation: [4, 5, 6] or [4, 6, 5]
    result = dfs(test_graph_1, 4, visited)
    assert 4 in result
    assert 5 in result
    assert 6 in result
    assert len(result) == 3
    assert visited[4] is True
    assert visited[5] is True
    assert visited[6] is True

def test_dfs_graph_2_start_at_4_isolated():
    """Tests dfs on test_graph_2 starting from an isolated vertex 4."""
    test_graph_2 = {0: [1, 2, 3], 1: [0, 3], 2: [0], 3: [0, 1], 4: [], 5: []}
    visited = [False] * 6
    expected = [4]
    assert dfs(test_graph_2, 4, visited) == expected
    assert visited[4] is True

def test_connected_components_graph_1():
    """Tests connected_components on test_graph_1."""
    test_graph_1 = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1], 4: [5, 6], 5: [4, 6], 6: [4, 5]}
    expected = [[0, 1, 3, 2], [4, 5, 6]]
    result = connected_components(test_graph_1)
    # Components might be returned in a different order, so we check set equality of components
    assert set(tuple(sorted(c)) for c in result) == set(tuple(sorted(c)) for c in expected)

def test_connected_components_graph_2():
    """Tests connected_components on test_graph_2."""
    test_graph_2 = {0: [1, 2, 3], 1: [0, 3], 2: [0], 3: [0, 1], 4: [], 5: []}
    expected = [[0, 1, 3, 2], [4], [5]]