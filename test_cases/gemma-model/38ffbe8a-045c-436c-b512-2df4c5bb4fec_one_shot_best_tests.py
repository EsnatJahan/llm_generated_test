import pytest
from source_module import get_point_key, exits_word, word_exists

def test_get_point_key_example():
    """Tests get_point_key with the example provided in the docstring."""
    assert get_point_key(10, 20, 1, 0) == 200

def test_get_point_key_basic():
    """Tests get_point_key with simple, small values."""
    # len_board=3, len_board_column=3, row=0, column=0 -> 3*3*0 + 0 = 0
    assert get_point_key(3, 3, 0, 0) == 0
    # len_board=2, len_board_column=2, row=1, column=1 -> 2*2*1 + 1 = 5
    assert get_point_key(2, 2, 1, 1) == 5

def test_exits_word_mismatch():
    """Tests exits_word when the starting cell does not match the required word character."""
    board = [["A", "B"]]
    word = "B"
    # Starting at (0, 0) which is 'A', looking for 'B'
    assert exits_word(board, word, 0, 0, 0, set()) == False

def test_exits_word_word_found_single_char():
    """Tests exits_word when the word is a single character and found."""
    board = [["A"]]
    word = "A"
    # word_index == len(word) - 1 (0 == 0), should return True
    assert exits_word(board, word, 0, 0, 0, set()) == True

def test_exits_word_word_not_found_single_char():
    """Tests exits_word when the word is a single character but not found."""
    board = [["B"]]
    word = "A"
    assert exits_word(board, word, 0, 0, 0, set()) == False

def test_exits_word_no_valid_neighbors():
    """Tests exits_word in a 1x1 board where the word is longer than 1."""
    board = [["A"]]
    word = "AB"
    # Fails immediately because it cannot find the next letter
    assert exits_word(board, word, 0, 0, 0, set()) == False

def test_exits_word_successful_path_simple():
    """Tests a simple successful path for exits_word."""
    board = [["A", "B"]]
    word = "AB"
    # Start at (0, 0)='A'. Try neighbor (0, 1)='B'. word_index=1 (last char). Returns True.
    assert exits_word(board, word, 0, 0, 0, set()) == True

def test_exits_word_successful_path_vertical():
    """Tests a successful path involving a vertical move."""
    board = [["A"], ["B"]]
    word = "AB"
    # Start at (0, 0)='A'. Try neighbor (1, 0)='B'. word_index=1 (last char). Returns True.
    assert exits_word(board, word, 0, 0, 0, set()) == True

def test_exits_word_failure_due_to_visited_set():
    """Tests that the visited set correctly prevents reusing cells."""
    board = [["A", "B"], ["C", "D"]]
    word = "ABCD"
    # Path A(0,0) -> B(0,1) -> D(1,1) [Invalid move, must be adjacent]
    # Let's test a path that forces a revisit if the logic were flawed, but here we test path exhaustion.
    # Test a path that fails because the next required letter is not reachable without revisiting.
    board_fail = [["A", "B"], ["C", "X"]]
    word_fail = "ABC"
    # A(0,0) -> B(0,1). Next needed is C. C is at (1,0).
    # If we try to go back to A, it should be blocked by visited_points_set.
    # Since the implementation only checks neighbors and adds to visited_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_point_key, exits_word, word_exists

def test_get_point_key_example():
    """Test get_point_key with the documented example."""
    assert get_point_key(10, 20, 1, 0) == 200

def test_exits_word_mismatch():
    """Test exits_word when the starting cell does not match the word character."""
    # FIX: This test ensures the initial check `board[row][column] != word[word_index]` returns False immediately.
    assert exits_word([["A"]], "B", 0, 0, 0, set()) == False

def test_exits_word_word_found_single_char():
    """Test exits_word when the word is a single character present in the board."""
    # This is a simple success case.
    assert exits_word([["A"]], "A", 0, 0, 0, set()) == True

def test_exits_word_no_valid_neighbors():
    """Test exits_word when the current cell matches, but no valid, unvisited neighbors exist."""
    # FIX: This covers the case where the word matches at the current cell, but the recursion fails because all neighbors are invalid (out of bounds or visited).
    # Using a 1x1 board and a word longer than 1 will force this path.
    assert exits_word([["A"]], "AB", 0, 0, 0, set()) == False

def test_exits_word_successful_path_simple():
    """Test exits_word with a simple successful path (e.g., 1x2 board)."""
    # FIX: Ensure a successful path through one neighbor is correctly found and returns True.
    board = [["A", "B"]]
    word = "AB"
    # Start at (0, 0) for 'A'
    assert exits_word(board, word, 0, 0, 0, {get_point_key(1, 2, 0, 0)}) == True

def test_exits_word_successful_path_complex():
    """Test exits_word with a successful path on a larger board."""
    # FIX: Test a more complex path to ensure backtracking and neighbor checking works correctly.
    board = [["A", "B"], ["C", "D"]]
    word = "AC"
    # Start at (0, 0) for 'A'. Should move to (1, 0) for 'C'.
    key_start = get_point_key(2, 2, 0, 0)
    assert exits_word(board, word, 0, 0, 0, {key_start}) == True

def test_word_exists_complex_success():
    """Test word_exists with a known successful case from doctests (ABCCED)."""
    # This verifies the main loop iterates and calls exits_word correctly.
    board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    word = "ABCCED"
    assert word_exists(board, word) == True

def test_word_exists_success_different_start():
    """Test word_exists where the word starts at a different cell."""
    # FIX: Ensure the main loop correctly tries starting at (1, 0) for 'S' (if applicable) or other valid starting points.
    board = [["A", "B"], ["S", "C"]]
    word = "SC"
    # Start at (1, 0) for 'S'. Should move to (1, 1) for 'C'.
    assert word_exists(board, word) == True

def test_word_exists_failure_path():
    """Test word_exists where the word exists but no path is possible (ABCB)."""
    # This verifies the backtracking correctly returns False when a path dead-ends.
    board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    word = "ABCB"
    assert word_exists(board, word) == False