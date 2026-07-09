import pytest
from collections import defaultdict
from source_module import *

def test_is_valid_sudoku_board_valid_example_1():
    """Tests a known valid Sudoku board configuration."""
    board = [
        ["5","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ]
    assert is_valid_sudoku_board(board) is True

def test_is_valid_sudoku_board_invalid_example_2():
    """Tests a known invalid Sudoku board configuration (violates rules)."""
    board = [
        ["8","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ]
    # This board is expected to be False based on doctest
    assert is_valid_sudoku_board(board) is False

def test_is_valid_sudoku_board_all_filled_valid():
    """Tests a board where all cells are filled and is valid."""
    board = [
        ["1","2","3","4","5","6","7","8","9"],
        ["4","5","6","7","8","9","1","2","3"],
        ["7","8","9","1","2","3","4","5","6"],
        ["2","1","4","3","5","6","8","9","7"],
        ["5","6","7","8","9","1","2","3","4"],
        ["8","9","1","2","3","4","5","6","7"],
        ["3","7","8","5","6","2","9","1","4"],
        ["6","4","5","9","7","8","3","2","1"],
        ["9","7","8","3","1","2","4","5","6"]
    ]
    assert is_valid_sudoku_board(board) is True

def test_is_valid_sudoku_board_invalid_all_filled():
    """Tests a board where all cells are filled and is invalid (violates row/col/box rules)."""
    # Violates row 0: '1' appears twice (if we change it to '1' in row 0 and row 1)
    # Let's create a clear violation: Row 0 has two '1's

# --- New tests from Iteration 2 ---
from collections import defaultdict
import pytest
from unittest.mock import patch
from source_module import *

def test_is_valid_sudoku_board_raises_value_error_for_non_9x9_board():
    """
    Test that is_valid_sudoku_board raises a ValueError if the input board is not 9x9.
    This covers the initial validation check.
    """
    # FIX: Test the ValueError raised when the board size is incorrect (e.g., 8x9)
    board_8x9 = [["1"] * 9] * 8
    with pytest.raises(ValueError, match="Sudoku boards must be 9x9 squares."):
        is_valid_sudoku_board(board_8x9)

    # FIX: Test the ValueError raised when the board is 9x1
    board_9x1 = [["1"]] * 9
    with pytest.raises(ValueError, match="Sudoku boards must be 9x9 squares."):
        is_valid_sudoku_board(board_9x1)

def test_is_valid_sudoku_board_valid_example_1():
    """
    Test case derived from doctest: A partially filled board that should be valid.
    """
    # FIX: Replicating the first doctest example to ensure coverage.
    board = [
        ["5","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ]
    assert is_valid_sudoku_board(board) is True

def test_is_valid_sudoku_board_invalid_example_2():
    """
    Test case derived from doctest: A partially filled board that should be invalid.
    """
    # FIX: Replicating the second doctest example to ensure coverage.
    board = [
        ["8","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ]
    assert is_valid_sudoku_board(board) is False

def test_is_valid_sudoku_board_all_filled_valid():
    """
    Test case derived from doctest: A fully filled, valid Sudoku board.
    """
    # FIX: Replicating the third doctest example.