import pytest
from source_module import all_pairs_shortest_path
import copy

def test_all_pairs_shortest_path_example_case():
    """
    Tests the function with the specific example provided in the docstring.
    """
    adjacency_matrix = [
        [0, 0.1, 0.101, 0.142, 0.277],
        [0.465, 0, 0.191, 0.192, 0.587],
        [0.245, 0.554, 0, 0.333, 0.931],
        [1.032, 0.668, 0.656, 0, 0.151],
        [0.867, 0.119, 0.352, 0.398, 0]
    ]
    expected_result = [
        [0, 0.1, 0.101, 0.142, 0.277],
        [0.436, 0, 0.191, 0.192, 0.343],
        [0.245, 0.345, 0, 0.333, 0.484],
        [0.706, 0.27, 0.461, 0, 0.151],
        [0.555, 0.119, 0.31, 0.311, 0]
    ]
    result = all_pairs_shortest_path(adjacency_matrix)
    
    # Use pytest.approx for floating point comparisons
    for i in range(5):
        for j in range(5):
            if adjacency_matrix[i][j] == 0 or result[i][j] == 0:
                assert result[i][j] == 0
            else:
                assert result[i][j] == pytest.approx(expected_result[i][j])

def test_all_pairs_shortest_path_identity_preservation():
    """
    Tests that the original adjacency matrix is preserved (deep copy is used).
    """
    original_matrix = [
        [0, 1, 5],
        [1, 0, 2],
        [5, 2, 0]
    ]
    # Create a deep copy to compare against the original input
    original_matrix_copy = copy.deepcopy(original_matrix)
    
    result = all_pairs_shortest_path(original_matrix)
    
    # Check if the original input matrix remains unchanged
    assert original_matrix == original_matrix_copy

def test_all_pairs_shortest_path_simple_case():
    """
    Tests a simple 2x2 matrix where paths are straightforward.
    """
    adjacency_matrix = [
        [0, 10],
        [5, 0]
    ]
    expected_result = [
        [0, 10],
        [5, 0]
    ]
    result = all_pairs_shortest_path(adjacency_matrix)
    
    assert result == expected_result

def test_all_pairs_shortest_path_path_improvement():
    """
    Tests a case where the path through an intermediate node shortens the distance.
    (i -> k -> j is shorter than i -> j directly)
    """
    adjacency_matrix = [
        [0, 1, 10],
        [10, 0, 1],
        [10, 10, 0]
    ]
    # Original: (0, 2) is 10. Path via 1: 1 + 1 = 2.
    expected_result = [
        [0, 1, 2],
        [10, 0, 1],
        [10, 10, 0]
    ]
    result = all_pairs_shortest_path(adjacency_matrix)
    
    assert result[0][2] == pytest.approx(2)