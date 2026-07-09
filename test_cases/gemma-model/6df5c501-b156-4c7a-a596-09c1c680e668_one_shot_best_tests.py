import pytest
from source_module import min_path_sum, fill_row

def test_min_path_sum_example_1():
    """Test min_path_sum with the first doctest example."""
    grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1],
    ]
    # Expected result from doctest is 7
    assert min_path_sum(grid) == 7

def test_min_path_sum_example_2():
    """Test min_path_sum with the second doctest example."""
    grid = [
        [1, 0, 5, 6, 7],
        [8, 9, 0, 4, 2],
        [4, 4, 4, 5, 1],
        [9, 6, 3, 1, 0],
        [8, 4, 3, 2, 7],
    ]
    # Expected result from doctest is 20
    assert min_path_sum(grid) == 20

def test_min_path_sum_none_input():
    """Test min_path_sum when input is None, expecting TypeError."""
    with pytest.raises(TypeError, match="The grid does not contain the appropriate information"):
        min_path_sum(None)

def test_min_path_sum_empty_row():
    """Test min_path_sum when the grid contains an empty row, expecting TypeError."""
    grid = [[]]
    with pytest.raises(TypeError, match="The grid does not contain the appropriate information"):
        min_path_sum(grid)

def test_min_path_sum_single_cell():
    """Test min_path_sum with a 1x1 grid."""
    grid = [[5]]
    assert min_path_sum(grid) == 5

def test_min_path_sum_simple_case():
    """Test min_path_sum with a simple 2x2 grid."""
    grid = [
        [1, 2],
        [3, 4],
    ]
    # Path 1->3->4 sum = 8. Path 1->2->4 sum = 7. Expected 7.
    assert min_path_sum(grid) == 7

def test_min_path_sum_with_zeros():
    """Test min_path_sum with a grid containing zeros."""
    grid = [
        [1, 0],
        [0, 1],
    ]
    # Path 1->0->1 sum = 2. Path 1->0->1 sum = 2.
    assert min_path_sum(grid) == 2

def test_fill_row_doctest():
    """Test fill_row using the provided doctest example."""
    current_row = [2, 2, 2]
    row_above = [1, 2, 3]
    expected = [3, 4, 5]
    result = fill_row(current_row, row_above)
    assert result == expected

def test_fill_row_simple_case():
    """Test fill_row with a simple case."""
    current_row = [10, 10]
    row_above = [1, 5]
    # current_row[0] = 10 + 1 = 11
    # current_row[1] = 10 + min(11, 5) = 10 + 5 = 15
    expected = [11, 15]
    result = fill_row(current_row, row_above)
    assert result == expected

def test_fill_row_decreasing_path():
    """Test fill_row where the minimum comes from the current row."""
    current_row = [5, 1, 10]
    row_above = [1, 1, 1]
    # current_row[0] = 5 + 1 = 6
    # current_row[1] = 1 + min(6, 1) = 1 + 1 = 2
    # current_row[2] = 10 + min(2, 1) = 10 + 2 = 12