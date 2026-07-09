import pytest
from source_module import pacific_atlantic, dfs

def test_pacific_atlantic_example_case():
    """
    Tests the pacific_atlantic function with the example matrix provided in the problem description.
    """
    matrix = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4]
    ]
    expected_result = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    
    result = pacific_atlantic(matrix)
    
    # Since the order does not matter, we check if the set of results matches the expected set.
    assert len(result) == len(expected_result)
    
    # Convert lists to sets of tuples for order-independent comparison
    result_set = set(tuple(sorted(coord)) for coord in result)
    expected_set = set(tuple(sorted(coord)) for coord in expected_result)
    
    assert result_set == expected_set

def test_pacific_atlantic_empty_matrix():
    """
    Tests pacific_atlantic with an empty matrix.
    """
    matrix = []
    assert pacific_atlantic(matrix) == []

def test_pacific_atlantic_matrix_with_one_row():
    """
    Tests pacific_atlantic with a single row matrix.
    """
    matrix = [[1, 2, 1]]
    # Pacific touches row 0, Atlantic touches row 0 (index 0) and row 0 (index 2)
    # (0, 0) can reach Pacific (top edge) and Atlantic (right edge)
    # (0, 2) can reach Pacific (top edge) and Atlantic (right edge)
    # (0, 1) can reach Pacific (top edge) and Atlantic (right edge)
    expected = [[0, 0], [0, 1], [0, 2]]
    result = pacific_atlantic(matrix)
    
    result_set = set(tuple(sorted(coord)) for coord in result)
    expected_set = set(tuple(sorted(coord)) for coord in expected)
    
    assert result_set == expected_set

def test_pacific_atlantic_matrix_with_one_column():
    """
    Tests pacific_atlantic with a single column matrix.
    """
    matrix = [[1], [2], [1]]
    # Pacific touches col 0, Atlantic touches col 0 (index 0) and col 0 (index 2)
    expected = [[0, 0], [1, 0], [2, 0]]
    result = pacific_atlantic(matrix)
    
    result_set = set(tuple(sorted(coord)) for coord in result)
    expected_set = set(tuple(sorted(coord)) for coord in expected)
    
    assert result_set == expected_set

def test_pacific_atlantic_all_same_height():
    """
    Tests a matrix where all heights are the same.
    """
    matrix = [
        [5, 5],
        [5, 5]
    ]
    # All cells should be reachable by both oceans if flow is allowed (height equal or lower)
    expected = [[0, 0], [0, 1], [1, 0], [1, 1]]
    result = pacific_atlantic(matrix)
    
    result_set = set(tuple(sorted(coord)) for coord in result)
    expected_set = set(tuple(sorted(coord)) for coord in expected)
    
    assert result_set == expected_set

def test_pacific_atlantic_matrix_with_zero_heights():
    """
    Tests a matrix containing zero heights.
    """
    matrix = [
        [0, 1],
        [1, 0]
    ]
    # (0, 0) -> Pacific (top) and Atlantic (left)
    # (0, 1) -> Pacific (top) and Atlantic (right)
    # (1, 0) -> Pacific (bottom) and Atlantic (left)
    # (