import pytest
from source_module import find_keyboard_row

def test_find_keyboard_row_example_case():
    """Test with the example case provided in the docstring."""
    words = ["Hello", "Alaska", "Dad", "Peace"]
    # 'Hello' (h, e, l, o) -> QWERTY or ASDFGHJKL? 'h' in ASDFGHJKL, 'e' in QWERTY, 'l' in ASDFGHJKL, 'o' in QWERTY. Not subset of one row.
    # 'Alaska' (a, l, a, s, k, a) -> 'a', 's', 'k' in ASDFGHJKL. 'l' in ASDFGHJKL. Subset of ASDFGHJKL.
    # 'Dad' (d, a, d) -> 'd' in ASDFGHJKL, 'a' in ASDFGHJKL. Subset of ASDFGHJKL.
    # 'Peace' (p, e, a, c, e) -> 'p', 'e' in QWERTY. 'a', 'c' not in QWERTY. Not subset of one row.
    # Expected output based on logic: ["Alaska", "Dad"]
    expected = ["Alaska", "Dad"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_qwertyp():
    """Test case where all words use only QWERTY keys."""
    words = ["Quick", "Type", "QWERTY"]
    expected = ["Quick", "Type", "QWERTY"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_asdfghjkl():
    """Test case where all words use only ASDFGHJKL keys."""
    words = ["Asdf", "Jkl", "Keyboard"]
    expected = ["Asdf", "Jkl", "Keyboard"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_all_on_zxcvbnm():
    """Test case where all words use only ZXCVBNM keys."""
    words = ["Zxcv", "Bnm", "Typing"]
    expected = ["Zxcv", "Bnm"] # "Typing" contains 'y' which is not in zxcvbnm
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_mixed_case_input():
    """Test that the function correctly handles mixed-case input by converting to lower case."""
    words = ["aLaska", "dAd"]
    # "aLaska" -> "alaska" (subset of ASDFGHJKL)
    # "dAd" -> "dad" (subset of ASDFGHJKL)
    expected = ["aLaska", "dAd"]
    result = find_keyboard_row(words)
    assert sorted(result) == sorted(expected)

def test_find_keyboard_row_empty_list():
    """Test with an empty list of words."""
    words = []
    expected = []
    result = find_keyboard_row(words)
    assert result == expected

def test_find_keyboard_row_no_matches():
    """Test case where no words match any keyboard row."""
    words = ["xyz", "qwe"]
    expected = []
    result = find_keyboard_row(words)
    assert result == expected

def test_find_keyboard_row_word_with_non_keyboard_char():
    """Test a word containing a character not present on any row (e.g., punctuation or numbers, though input is assumed to be words)."""
    # Since the logic checks if set(word.lower()) is a subset of a key set,
    # if a word contains a character not in 'qwertyuiop', 'asdfghjkl', or 'zxcvbnm', it won't match.
    words = ["word1", "Alaska"]
    # "word1" contains 'w', 'o', 'r', 'd', '1'. '1' is not in any set.
    # "Alaska" matches ASDFGHJKL.
    expected = ["Alaska"]
    result = find_keyboard_row(words)