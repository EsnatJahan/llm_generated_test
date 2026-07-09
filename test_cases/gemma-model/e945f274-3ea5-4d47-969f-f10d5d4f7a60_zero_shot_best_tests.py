from collections import defaultdict
import pytest
from source_module import valid_solution_hashtable, valid_solution, valid_solution_set

def test_valid_solution_hashtable_valid_board():
    """Test valid_solution_hashtable with a known valid Sudoku solution."""
    # A standard valid Sudoku solution (0 represents empty, but this function checks for non-zero/non-zero conflicts)
    # Note: The implementation checks if value_row or value_col is 0, returning False if it is.
    # The docstring implies boards containing zeroes are invalid, but the logic inside checks:
    # if not value_row or value_col == 0: return False
    # This means a valid solution must contain only 1-9 in the checks performed.
    board = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9]
    ]
    assert valid_solution_hashtable(board) is True

def test_valid_solution_hashtable_invalid_row_conflict():
    """Test valid_solution_hashtable when a row has duplicate numbers."""
    board = [
        [1, 1, 3, 4, 5, 6, 7, 8, 9],  # Duplicate 1
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9]
    ]
    assert valid_solution_hashtable(board) is False

def test_valid_solution_hashtable_invalid_column_conflict():
    """Test valid_solution_hashtable when a column has duplicate numbers."""