import pytest
from source_module import min_path_sum, fill_row

def test_min_path_sum_example_1():
    """Tests min_path_sum with the first doctest example."""
    grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1],
    ]
    # Expected result from doctest is 7
    assert min_path_sum(grid) == 7

def test_min_path_sum_example_2():
    """Tests min_path_sum with the second doctest example."""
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
    """Tests min_path_sum when input is None, expecting TypeError."""
    with pytest.raises(TypeError, match="The grid does not contain the appropriate information"):
        min_path_sum(None)

def test_min_path_sum_empty_row():
    """Tests min_path_sum when the grid contains an empty row, expecting TypeError."""
    with pytest.raises(TypeError, match="The grid does not contain the appropriate information"):
        min_path_sum([[]])

def test_min_path_sum_single_cell():
    """Tests min_path_sum with a 1x1 grid."""
    grid = [[5]]
    assert min_path_sum(grid) == 5

def test_min_path_sum_simple_case():
    """Tests min_path_sum with a simple 2x2 grid."""
    grid = [
        [1, 2],
        [3, 4],
    ]
    # Path 1->3->4 sum = 8
    # Path 1->2->4 sum = 7
    assert min_path_sum(grid) == 7

def test_min_path_sum_with_zeros():
    """Tests min_path_sum with a grid containing zeros."""
    grid = [
        [1, 0],
        [0, 1],
    ]
    # Path 1->0->1 sum = 2
    # Path 1->0->1 sum = 2
    assert min_path_sum(grid) == 2

def test_fill_row_doctest_case():
    """Tests fill_row using the provided doctest example."""
    current_row = [2, 2, 2]
    row_above = [1, 2, 3]
    expected = [3, 4, 5]
    result = fill_row(current_row, row_above)
    assert result == expected

def test_fill_row_simple_case():
    """Tests fill_row with a simple case."""
    current_row = [10, 20]
    row_above = [1, 5]
    # current_row[0] = 10 + 1 = 11
    # current_row[1] = 20 + min(11, 5) = 20 + 5 = 25
    expected = [11, 25]
    result = fill_row(current_row, row_above)
    assert result == expected

def test_fill_row_with_negative_min():
    """Tests fill_row where the minimum comes from the current row."""
    current_row = [10, 20]
    row_above = [1, 100]
    # current_row[0] = 10 + 1 = 11
    # current_row[1] = 20 + min(11, 100) = 20 + 11 = 31
    expected = [11, 31]
    result = fill_row(current_row, row_above)
    assert result == expected