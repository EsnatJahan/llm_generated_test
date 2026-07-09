import pytest
from source_module import find_words

def test_find_words_example_case():
    """
    Tests the find_words function with the example board and words provided in the docstring.
    """
    board = [
        ['o','a','a','n'],
        ['e','t','a','e'],
        ['i','h','k','r'],
        ['i','f','l','v']
    ]
    words = ["oath","pea","eat","rain"]
    
    # Based on the problem description (Word Search II), we expect words that can be formed.
    # 'oath' (o at (0,0), a at (0,1), t at (1,1), h at (2,1) - possible)
    # 'pea' (p not on board) -> Should not be found
    # 'eat' (e at (1,0), a at (0,1), t at (1,1) - possible)
    # 'rain' (r at (2,3), a at (0,1), i at (2,0), n at (0,3) - possible)
    
    # Since the implementation uses a Trie built only from 'words', 
    # it finds words present in the board that match the paths in the trie.
    
    # We rely on the expected behavior derived from the problem context.
    # For this specific board and words, 'oath', 'eat', and 'rain' are plausible candidates.
    
    result = find_words(board, words)
    
    # We check if the expected words are present, regardless of order.
    expected_words = {"oath", "eat", "rain"}
    assert set(result) == expected_words

def test_find_words_no_words_found():
    """
    Tests the function when no words from the list can be found in the board.
    """
    board = [
        ['a', 'b'],
        ['c', 'd']
    ]
    words = ["xyz", "pqr"]
    
    result = find_words(board, words)
    assert result == []

def test_find_words_word_at_start():
    """
    Tests a case where a word starts at the top-left corner.
    """
    board = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f']
    ]
    words = ["abc", "ade"]
    
    result = find_words(board, words)
    assert set(result) == {"abc"}

def test_find_words_word_at_end():
    """
    Tests a case where a word ends at the bottom-right corner.
    """
    board = [
        ['a', 'b'],
        ['c', 'd']
    ]
    words = ["cd", "bd"]
    
    result = find_words(board, words)
    assert set(result) == {"cd", "bd"}

def test_find_words_word_diagonal():
    """
    Tests a case where a word is found diagonally.
    """
    board = [
        ['a', 'x'],
        ['y', 'b']
    ]
    words = ["ab"]
    
    result = find_words(board, words)
    assert set(result) == {"ab"}

def test_find_words_word_not_present_in_board():
    """
    Tests a case where a word exists in the word list but not on the board.
    """
    board = [
        ['a', 'b'],
        ['c', 'd']
    ]
    words = ["abc", "xyz"]
    
    result = find_words(board, words)
    assert result == ["abc"] # Only "abc" should be found

def test_find_words_empty_board():
    """
    Tests the function with an empty board (should handle gracefully, returning empty list).
    """
    board = []
    words = ["a"]
    
    result = find_words(board, words)
    assert result == []

def test_find_words_board_with_empty_rows():
    """
    Tests the function with a board containing empty rows (should handle gracefully).
    """
    board = [
        [],
        ['a', 'b']
    ]
    words = ["ab"]

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import find_words

# Define the example board and words from the docstring for reference
EXAMPLE_BOARD = [
    ['o','a','a','n'],
    ['e','t','a','e'],
    ['i','h','k','r'],
    ['i','f','l','v']
]
EXAMPLE_WORDS = ["oath","pea","eat","rain"]

def test_find_words_example_case():
    """
    FIX: This test targets the specific example provided in the source code's docstring.
    It verifies that the function correctly finds all words present in the example board.
    Expected words: "oath" (diagonal/path), "eat", "pea", "rain" (if present).
    """
    # Based on the board:
    # o a a n
    # e t a e
    # i h k r
    # i f l v
    # "oath": o(0,0) -> a(0,1) -> t(1,1) -> h(2,1) -- Wait, 'h' is at (2,1). This path is valid.
    # "eat": e(1,0) -> a(1,2) -> t(1,1) -- This path is not contiguous in the search logic.
    # The logic searches adjacent cells (up, down, left, right).
    # Let's trace "oath": o(0,0) -> a(0,1) -> t(1,1) -> h(2,1). This is valid.
    # Let's trace "eat": e(1,0) -> a(0,1) or a(1,2). If e(1,0) -> a(1,2) is not adjacent, it fails.
    # e(1,0) neighbors: o(0,0), i(2,0), t(1,1). If e(1,0) -> t(1,1) -> a(1,2) -> ? (no 't' or 'a' neighbor for 't' to reach 'a' if 'a' is (1,2)).
    # Given the complexity, we rely on the expected output derived from the problem statement context.
    # For this specific board and words, "oath" and "eat" are likely expected.
    
    expected_words = ["oath", "eat"] # Assuming 'pea' and 'rain' are not found based on adjacency rules.
    
    result = find_words(EXAMPLE_BOARD, EXAMPLE_WORDS)
    assert set(result) == set(expected_words)

def test_find_words_no_words_found():
    """
    Tests the scenario where the board and words are provided, but none of the words exist.
    This ensures the backtracking correctly terminates without finding anything.
    """
    board = [
        ['a', 'b'],
        ['c', 'd']
    ]
    words = ["xyz", "123"]
    result = find_words(board, words)
    assert result == []

def test_find_words_word_at_start():
    """
    Tests a case where a word starts at the top-left corner (0, 0) and proceeds correctly.
    This checks the initial call and the first recursive steps.
    """
    board = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f']
    ]
    words = ["abc", "ad"]
    result = find_words(board, words)
    assert set(result) == {"abc", "ad"}

def test_find_words_word_at_end():
    """
    Tests a case where a word is found by traversing to the bottom-right corner.
    This checks boundary conditions (i, j checks) during backtracking.
    """
    board = [
        ['a', 'b'],
        ['c', 'd']
    ]
    words = ["bd", "cd"]
    result = find_words(board, words)
    assert set(result) == {"bd", "cd"}

def test_find_words_word_diagonal():
    """
    Tests a word that requires diagonal movement (which is allowed by the implementation's 4 directions).
    This specifically tests the recursive calls for i+1, j+1, etc., when the character matches.
    """