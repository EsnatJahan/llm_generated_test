import pytest
from source_module import longest_non_repeat_v1, longest_non_repeat_v2, get_longest_non_repeat_v1, get_longest_non_repeat_v2, get_longest_non_repeat_v3

def test_longest_non_repeat_v1_example_case():
    """Test longest_non_repeat_v1 with a standard repeating string."""
    string = "abcabcbb"
    # Expected length is 3 ("abc")
    assert longest_non_repeat_v1(string) == 3

def test_longest_non_repeat_v1_all_same_chars():
    """Test longest_non_repeat_v1 when all characters are the same."""
    string = "bbbbb"
    assert longest_non_repeat_v1(string) == 1

def test_longest_non_repeat_v1_no_repeats():
    """Test longest_non_repeat_v1 when there are no repeating characters."""
    string = "abcdefg"
    assert longest_non_repeat_v1(string) == 7

def test_longest_non_repeat_v1_pwwkew():
    """Test longest_non_repeat_v1 with 'pwwkew'."""
    string = "pwwkew"
    # Longest substrings are "pw", "wk", "kew" (length 3)
    assert longest_non_repeat_v1(string) == 3

def test_longest_non_repeat_v1_empty_string():
    """Test longest_non_repeat_v1 with an empty string."""
    string = ""
    assert longest_non_repeat_v1(string) == 0

def test_longest_non_repeat_v1_none_input():
    """Test longest_non_repeat_v1 with None input."""
    assert longest_non_repeat_v1(None) == 0

def test_get_longest_non_repeat_v1_example_case():
    """Test get_longest_non_repeat_v1 with a standard repeating string."""
    string = "abcabcbb"
    # Expected: (3, "abc")
    length, sub = get_longest_non_repeat_v1(string)
    assert length == 3
    assert sub == "abc"

def test_get_longest_non_repeat_v1_all_same_chars():
    """Test get_longest_non_repeat_v1 when all characters are the same."""
    string = "bbbbb"
    # Expected: (1, "b")
    length, sub = get_longest_non_repeat_v1(string)
    assert length == 1
    assert sub == "b"

def test_get_longest_non_repeat_v1_no_repeats():
    """Test get_longest_non_repeat_v1 when there are no repeating characters."""
    string = "abcdefg"
    # Expected: (7, "abcdefg")
    length, sub = get_longest_non_repeat_v1(string)
    assert length == 7
    assert sub == "abcdefg"

def test_get_longest_non_repeat_v1_empty_string():
    """Test get_longest_non_repeat_v1 with an empty string."""
    string = ""
    # Expected: (0, '')
    length, sub = get_longest_non_repeat_v1(string)
    assert length == 0
    assert sub == ""

def test_get_longest_non_repeat_v1_none_input():
    """Test get_longest_non_repeat_v1 with None input."""
    # Expected: (0, '')
    length, sub = get_longest_non_repeat_v1(None)
    assert length == 0
    assert sub == ''

def test_longest_non_repeat_v2_example_case():
    """Test longest_non_repeat_v2 with a standard repeating string."""
    string = "abcabcbb"
    # Expected length is 3 ("abc")
    assert longest_non_repeat_v2(string) == 3

def test_longest_non_repeat_v2_all_same_chars():
    """Test longest_non_repeat_v2 when all characters are the same."""
    string = "bbbbb"
    assert longest_non_repeat_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import longest_non_repeat_v1, longest_non_repeat_v2, get_longest_non_repeat_v1, get_longest_non_repeat_v2, get_longest_non_repeat_v3

def test_longest_non_repeat_v1_edge_case_single_char():
    """Test case for longest_non_repeat_v1 with a single character string."""
    # FIX: Testing a single character string to ensure base case logic is sound.
    assert longest_non_repeat_v1("a") == 1

def test_longest_non_repeat_v1_empty_string():
    """Test case for longest_non_repeat_v1 with an empty string."""
    # This case was likely covered, but explicitly testing for robustness.
    assert longest_non_repeat_v1("") == 0

def test_longest_non_repeat_v1_none_input():
    """Test case for longest_non_repeat_v1 when input is None."""
    # This case was likely covered, but explicitly testing for robustness.
    assert longest_non_repeat_v1(None) == 0

def test_longest_non_repeat_v1_all_same_chars():
    """Test case for longest_non_repeat_v1 where all characters are the same."""
    # This case was likely covered, but explicitly testing for robustness.
    assert longest_non_repeat_v1("bbbbb") == 1

def test_longest_non_repeat_v1_example_case():
    """Test case for longest_non_repeat_v1 with the example string 'abcabcbb'."""
    # This case was likely covered, but explicitly testing for robustness.
    assert longest_non_repeat_v1("abcabcbb") == 3

def test_longest_non_repeat_v1_no_repeats():
    """Test case for longest_non_repeat_v1 with no repeating characters."""
    # This case was likely covered, but explicitly testing for robustness.
    assert longest_non_repeat_v1("abcdefg") == 7

def test_longest_non_repeat_v1_pwwkew():
    """Test case for longest_non_repeat_v1 with 'pwwkew'."""
    # This case was likely covered, but explicitly testing for robustness.
    assert longest_non_repeat_v1("pwwkew") == 3

def test_longest_non_repeat_v1_long_string_with_repeats():
    """Test case for longest_non_repeat_v1 with a longer string to check sliding window logic."""
    # FIX: Testing a longer string to ensure the sliding window logic correctly updates max_length.
    assert longest_non_repeat_v1("dvdf") == 3 # "vdf" or "df" -> wait, "dvdf" -> "vdf" length 3, "dv" length 2, "df" length 2. Max is 3.
    assert longest_non_repeat_v1("abba") == 2

def test_longest_non_repeat_v2_example_case():
    """Test case for longest_non_repeat_v2 with the example string 'abcabcbb'."""
    # FIX: Testing v2 implementation against the known result for the example.
    assert longest_non_repeat_v2("abcabcbb") == 3

def test_longest_non_repeat_v2_pwwkew():
    """Test case for longest_non_repeat_v2 with 'pwwkew'."""
    # FIX: Testing v2 implementation against the known result for the example.
    assert longest_non_repeat_v2("pwwkew") == 3

def test_longest_non_repeat_v2_bbbbb():
    """Test case for longest_non_repeat_v2 with 'bbbbb'."""
    # FIX: Testing v2 implementation against the known result for the example.
    assert longest_non_repeat_v2("bbbbb") == 1

def test_longest_non_repeat_v2_empty_string():
    """Test case for longest_non_repeat_v2 with an empty string."""
    assert longest_non_repeat_v2("") == 0