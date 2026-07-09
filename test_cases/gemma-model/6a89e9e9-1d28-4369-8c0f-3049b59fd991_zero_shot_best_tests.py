import pytest
from source_module import find_keyboard_row

def test_find_keyboard_row_example_case():
    """
    Tests the example case provided in the docstring.
    Input: ["Hello", "Alaska", "Dad", "Peace"]
    Expected Output: ["Alaska", "Dad"]
    """
    words = ["Hello", "Alaska", "Dad", "Peace"]
    expected = ["Alaska", "Dad"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_q_row():
    """
    Tests a case where all words can be typed using only the 'qwertyuiop' row.
    """
    words = ["Quick", "Type", "Top"]
    expected = ["Quick", "Type", "Top"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_a_s_d_row():
    """
    Tests a case where all words can be typed using only the 'asdfghjkl' row.
    """
    words = ["Ask", "Sad", "Jack"]
    expected = ["Ask", "Sad", "Jack"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_z_x_c_row():
    """
    Tests a case where all words can be typed using only the 'zxcvbnm' row.
    """
    words = ["Zinc", "Vibe", "Man"]
    expected = ["Zinc", "Vibe", "Man"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_mixed_rows():
    """
    Tests a case with words belonging to different keyboard rows.
    """
    words = ["Hello", "Alaska", "Dad", "Peace"]
    # 'Hello' (h, e, l, o are mixed) -> Fails
    # 'Alaska' (a, l, a, s, k are on 'asdfghjkl') -> Passes
    # 'Dad' (d, a, d are on 'asdfghjkl') -> Passes
    # 'Peace' (p, e, a, c, e are mixed) -> Fails
    expected = ["Alaska", "Dad"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_empty_input_list():
    """
    Tests the behavior with an empty list of words.
    """
    words = []
    expected = []
    result = find_keyboard_row(words)
    assert result == expected

def test_find_keyboard_row_no_matching_words():
    """
    Tests a case where no words match any keyboard row.
    """
    words = ["Python", "Testing"]
    expected = []
    result = find_keyboard_row(words)
    assert result == expected

def test_find_keyboard_row_case_insensitivity():
    """
    Tests that the function correctly handles mixed-case input words by converting to lower case.
    """
    words = ["aSk", "dAd"]
    # "aSk" -> 'a', 's', 'k' (on 'asdfghjkl') -> Should pass
    # "dAd" -> 'd', 'a', 'd' (on 'asdfghjkl') -> Should pass
    expected = ["aSk", "dAd"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_word_longer_than_row():
    """
    Tests a word that contains letters from multiple rows, ensuring it is excluded.
    'Hello' contains 'h' (row 2) and 'e', 'l', 'o' (row 1).
    """
    words = ["Hello"]
    expected = []
    result = find_keyboard_row(words)
    assert result == expected

def test_find_keyboard_row_word_with_only_one_letter():
    """
    Tests a single-letter word that exists on a keyboard row.
    """
    words = ["Q"]

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import find_keyboard_row

def test_find_keyboard_row_example_case():
    """
    Test case based on the docstring example: Input: ["Hello", "Alaska", "Dad", "Peace"]
    Expected Output: ["Alaska", "Dad"]
    'Alaska' is on the 'asdfghjkl' row.
    'Dad' is on the 'asdfghjkl' row.
    'Hello' (h, e, l, o) -> h, l are on row 2, e, o are on row 1. Fails.
    'Peace' (p, e, a, c, e) -> p on row 1, e on row 1, a on row 2, c on row 3. Fails.
    """
    words = ["Hello", "Alaska", "Dad", "Peace"]
    expected = ["Alaska", "Dad"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_q_row():
    """
    FIX: This test failed previously. It checks if all words are exclusively on the 'qwertyuiop' row.
    Test words: "QWERTY", "TOP", "Q"
    """
    words = ["QWERTY", "TOP", "Q"]
    expected = ["QWERTY", "TOP", "Q"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_a_s_d_row():
    """
    FIX: This test failed previously. It checks if all words are exclusively on the 'asdfghjkl' row.
    Test words: "ASDF", "JKL", "ASD"
    """
    words = ["ASDF", "JKL", "ASD"]
    expected = ["ASDF", "JKL", "ASD"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_z_x_c_row():
    """
    FIX: This test failed previously. It checks if all words are exclusively on the 'zxcvbnm' row.
    Test words: "ZXCV", "BNM", "Z"
    """
    words = ["ZXCV", "BNM", "Z"]
    expected = ["ZXCV", "BNM", "Z"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_mixed_rows():
    """
    This test checks a mix of words from different rows to ensure correct filtering.
    Words: "Hello" (mixed), "Alaska" (row 2), "Dad" (row 2), "Peace" (mixed)
    Expected: ["Alaska", "Dad"]
    """
    words = ["Hello", "Alaska", "Dad", "Peace"]
    expected = ["Alaska", "Dad"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_empty_input_list():
    """
    This test checks the edge case where the input list is empty.
    Expected output should be an empty list.
    """
    words = []
    expected = []
    result = find_keyboard_row(words)
    assert result == expected

def test_find_keyboard_row_no_matching_words():
    """
    This test checks the edge case where no words match any keyboard row.
    Test words: "xyz", "qaz"
    Expected output should be an empty list.
    """
    words = ["xyz", "qaz"]
    expected = []
    result = find_keyboard_row(words)
    assert result == expected

def test_find_keyboard_row_case_insensitive():
    """
    This test checks that the function correctly handles mixed-case input words,
    as the implementation converts the word to lower case before checking subsets.
    Test words: "aSkA", "dAd"
    Expected: ["aSkA", "dAd"] (original casing should be preserved)
    """
    words = ["aSkA", "dAd"]
    expected = ["aSkA", "dAd"]
    result = find