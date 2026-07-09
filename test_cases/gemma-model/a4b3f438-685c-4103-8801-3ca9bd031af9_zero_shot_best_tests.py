import pytest
import copy
from source_module import all_pairs_shortest_path

def test_example_case_from_docstring():
    """
    Tests the function with the specific example provided in the docstring.
    """
    a = [[0, 0.1, 0.101, 0.142, 0.277],
         [0.465, 0, 0.191, 0.192, 0.587],
         [0.245, 0.554, 0, 0.333, 0.931],
         [1.032, 0.668, 0.656, 0, 0.151],
         [0.867, 0.119, 0.352, 0.398, 0]]

    expected_result = [[0, 0.1, 0.101, 0.142, 0.277],
                       [0.436, 0, 0.191, 0.192, 0.343],
                       [0.245, 0.345, 0, 0.333, 0.484],
                       [0.706, 0.27, 0.461, 0, 0.151],
                       [0.555, 0.119, 0.31, 0.311, 0]]

    result = all_pairs_shortest_path(a)
    assert result == expected_result

def test_empty_matrix():
    """
    Tests the function with an empty adjacency matrix (though size 0 might be tricky,
    we test size 1 as the smallest valid case).
    """
    a = []
    expected = []
    result = all_pairs_shortest_path(a)
    assert result == expected

def test_single_node_matrix():
    """
    Tests the function with a 1x1 matrix.
    """
    a = [[0]]
    expected = [[0]]
    result = all_pairs_shortest_path(a)
    assert result == expected

def test_simple_graph_two_nodes():
    """
    Tests a simple 2x2 graph.
    """
    a = [[0, 5],
         [1, 0]]
    # Initial: [[0, 5], [1, 0]]
    # k=0:
    # i=1, j=1: new_array[1][1] = min(0, new_array[1][0] + new_array[0][1]) = min(0, 1 + 5) = 0
    # k=1:
    # i=0, j=0: new_array[0][0] = min(0, new_array[0][1] + new_array[1][0]) = min(0, 5 + 1) = 0
    expected = [[0, 5],
                [1, 0]]
    result = all_pairs_shortest_path(a)
    assert result == expected

def test_graph_with_direct_path_improvement():
    """
    Tests a case where the initial matrix has a longer path that can be improved
    by going through an intermediate node (Floyd-Warshall logic).
    """
    a = [[0, 10, 100],
         [1, 0, 1],
         [1000, 1000, 0]]
    # Initial: [[0, 10, 100], [1, 0, 1], [1000, 1000, 0]]
    # After k=0:
    # new[1][2] = min(1, new[1][0] + new[0][2]) = min(1, 1 + 100) = 1
    # After k=1:
    # new[0][2] = min(100, new[0][1] + new[1][2]) = min(100, 10 + 1) = 11
    # After k=2: