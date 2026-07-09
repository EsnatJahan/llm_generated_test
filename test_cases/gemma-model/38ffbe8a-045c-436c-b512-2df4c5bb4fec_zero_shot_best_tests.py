import pytest
from source_module import get_point_key, exits_word, word_exists

def test_get_point_key_basic():
    """Test get_point_key with a standard input based on doctest."""
    assert get_point_key(10, 20, 1, 0) == 200

def test_get_point_key_zero_indices():
    """Test get_point_key when row and column are zero."""
    # 10 * 20 * 0 + 0 = 0
    assert get_point_key(10, 20, 0, 0) == 0

def test_get_point_key_max_indices():
    """Test get_point_key with maximum possible indices."""
    # 10 * 20 * 9 + 19 = 1800 + 19 = 1819
    assert get_point_key(10, 20, 9, 19) == 1819

def test_exits_word_mismatch_char():
    """Test exits_word returns False when the starting cell character does not match the word character."""
    board = [["A"]]
    word = "B"
    # Based on doctest: exits_word([["A"]], "B", 0, 0, 0, set()) -> False
    assert exits_word(board, word, 0, 0, 0, set()) is False

def test_exits_word_word_found_at_end():
    """Test exits_word returns True when the word is found at the current cell (base case)."""
    board = [["A"]]
    word = "A"
    # If word_index == len(word) - 1, it should return True
    assert exits_word(board, word, 0, 0, 0, set()) is True

def test_exits_word_no_path_possible():
    """Test exits_word returns False when no valid path exists for the suffix."""
    board = [["A", "B"]]
    word = "AB"
    # Start at (0, 1) with word "AB" (index 0)
    # If we start at B, it should fail to find A next.
    # Test starting at B (0, 1) for word "AB"
    assert exits_word(board, word, 0, 1, 0, {get_point_key(2, 2, 0, 1)}) is False

def test_exits_word_path_found_horizontally():
    """Test exits_word finds a path horizontally."""
    board = [["A", "B"]]
    word = "AB"
    # Start at A (0, 0) for word "AB"
    # Should find B at (0, 1)
    key_a = get_point_key(1, 2, 0, 0)
    assert exits_word(board, word, 0, 0, 0, {key_a}) is True

def test_exits_word_path_found_vertically():
    """Test exits_word finds a path vertically."""
    board = [["A"], ["B"]]
    word = "AB"
    # Start at A (0, 0) for word "AB"
    # Should find B at (1, 0)
    key_a = get_point_key(2, 1, 0, 0)
    assert exits_word(board, word, 0, 0, 0, {key_a}) is True

def test_exits_word_path_blocked_by_visited():
    """Test exits_word correctly handles visited points to prevent cycles/reuse."""
    board = [["A", "B"], ["C", "D"]]
    word = "ABCD"
    # Path A(0,0) -> B(0,1) -> D(1,1) -> C(1,0)
    # Start at A(0,0) for "ABCD"
    key_a = get_point_key(2, 2, 0, 0)
    
    # Try path A(0,0) -> B(0,1)
    # Then try to go to D(1,1)
    # Then try to go to C(1,0)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_point_key, exits_word, word_exists

def test_get_point_key_basic():
    """Test get_point_key with the example provided in the docstring."""
    assert get_point_key(10, 20, 1, 0) == 200

def test_get_point_key_zero_indices():
    """Test get_point_key when row and column are 0."""
    # Expected: 10 * 20 * 0 + 0 = 0
    assert get_point_key(10, 20, 0, 0) == 0

def test_get_point_key_max_indices():
    """Test get_point_key with maximum valid indices."""
    # Expected: 10 * 20 * 9 + 19 = 1800 + 19 = 1819
    assert get_point_key(10, 20, 9, 19) == 1819

def test_exits_word_mismatch_char():
    """Test exits_word returns False when the starting cell does not match the word character."""
    # FIX: This covers the initial check in exits_word.
    board = [["A"]]
    word = "B"
    # Calling exits_word(board, word, 0, 0, 0, set())
    assert exits_word(board, word, 0, 0, 0, set()) == False

def test_exits_word_word_found_at_end():
    """Test exits_word returns True when the current cell matches the last character of the word."""
    # FIX: This covers the base case where word_index == len(word) - 1.
    board = [["A"]]
    word = "A"
    # Calling exits_word(board, word, 0, 0, 0, set())
    assert exits_word(board, word, 0, 0, 0, set()) == True

def test_exits_word_no_path_possible():
    """Test exits_word returns False when no valid path exists from the current cell."""
    # FIX: This covers the case where all neighbors are invalid or lead to dead ends.
    board = [["A"]]
    word = "AB"
    # Calling exits_word(board, word, 0, 0, 0, set())
    assert exits_word(board, word, 0, 0, 0, set()) == False

def test_exits_word_path_found_horizontally():
    """Test exits_word finds a path horizontally."""
    # FIX: Explicitly test a successful horizontal path.
    board = [["A", "B"]]
    word = "AB"
    # Starting at (0, 0) with 'A'
    # Should try (0, 1) with 'B', which succeeds.
    assert exits_word(board, word, 0, 0, 0, set()) == True

def test_exits_word_path_found_vertically():
    """Test exits_word finds a path vertically."""
    # FIX: Explicitly test a successful vertical path.
    board = [["A"], ["B"]]
    word = "AB"
    # Starting at (0, 0) with 'A'
    # Should try (1, 0) with 'B', which succeeds.
    assert exits_word(board, word, 0, 0, 0, set()) == True

def test_word_exists_success_complex():
    """Test word_exists with the complex example that should return True."""
    # FIX: Verifying the known correct value for the main example.
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "ABCCED"
    assert word_exists(board, word) == True

def test_word_exists_success_word_at_end():
    """Test word_exists where the word ends on a cell."""
    # FIX: Verifying the known correct value for "SEE".
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "SEE"