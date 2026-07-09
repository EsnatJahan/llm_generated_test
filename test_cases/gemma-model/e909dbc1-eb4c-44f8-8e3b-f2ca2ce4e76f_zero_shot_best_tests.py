import pytest
from source_module import longest_non_repeat_v1, longest_non_repeat_v2, get_longest_non_repeat_v1, get_longest_non_repeat_v2, get_longest_non_repeat_v3

def test_longest_non_repeat_v1_basic_case():
    """Test longest_non_repeat_v1 with a standard string."""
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

def test_longest_non_repeat_v1_empty_string():
    """Test longest_non_repeat_v1 with an empty string."""
    string = ""
    assert longest_non_repeat_v1(string) == 0

def test_longest_non_repeat_v1_none_input():
    """Test longest_non_repeat_v1 with None input."""
    assert longest_non_repeat_v1(None) == 0

def test_longest_non_repeat_v1_complex_case():
    """Test longest_non_repeat_v1 with a complex pattern."""
    string = "pwwkew"
    # Longest substring without repeating characters is "wke" or "kew", length 3
    assert longest_non_repeat_v1(string) == 3

def test_longest_non_repeat_v2_basic_case():
    """Test longest_non_repeat_v2 with a standard string."""
    string = "abcabcbb"
    # Expected length is 3 ("abc")
    assert longest_non_repeat_v2(string) == 3

def test_longest_non_repeat_v2_all_same_chars():
    """Test longest_non_repeat_v2 when all characters are the same."""
    string = "bbbbb"
    assert longest_non_repeat_v2(string) == 1

def test_longest_non_repeat_v2_no_repeats():
    """Test longest_non_repeat_v2 when there are no repeating characters."""
    string = "abcdefg"
    assert longest_non_repeat_v2(string) == 7

def test_longest_non_repeat_v2_empty_string():
    """Test longest_non_repeat_v2 with an empty string."""
    string = ""
    assert longest_non_repeat_v2(string) == 0

def test_longest_non_repeat_v2_none_input():
    """Test longest_non_repeat_v2 with None input."""
    assert longest_non_repeat_v2(None) == 0

def test_get_longest_non_repeat_v1_basic_case():
    """Test get_longest_non_repeat_v1 with a standard string."""
    string = "abcabcbb"
    # Expected: length 3, substring "abc" (or "bca" etc. depending on implementation, but based on logic it should find one of length 3)
    # Tracing v1: i=0, a: j=0, dict={'a':1}, max_len=1, sub='a'
    # i=1, b: j=0, dict={'a':1, 'b':2}, max_len=2, sub='ab'
    # i=2, c: j=0, dict={'a':1, 'b':2, 'c':3}, max_len=3, sub='abc'
    # i=3, a: j=1, dict={'a':4, 'b':2, 'c':3}, max_len=3, sub='bca' (i-j+1 = 3-1+1 = 3). max_length remains 3.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import longest_non_repeat_v1, longest_non_repeat_v2, get_longest_non_repeat_v1, get_longest_non_repeat_v2, get_longest_non_repeat_v3

def test_longest_non_repeat_v1_edge_case_none():
    """Test longest_non_repeat_v1 handles None input correctly, returning 0."""
    # FIX: Test the explicit None check in longest_non_repeat_v1.
    assert longest_non_repeat_v1(None) == 0

def test_longest_non_repeat_v1_empty_string():
    """Test longest_non_repeat_v1 handles an empty string."""
    # FIX: Test the empty string case, which should result in 0.
    assert longest_non_repeat_v1("") == 0

def test_longest_non_repeat_v1_basic_case():
    """Test longest_non_repeat_v1 with a standard case ('abcabcbb')."""
    # FIX: Re-verify a known case to ensure correctness. Expected length is 3 ("abc").
    assert longest_non_repeat_v1("abcabcbb") == 3

def test_longest_non_repeat_v1_all_same_chars():
    """Test longest_non_repeat_v1 when all characters are the same ('bbbbb')."""
    # FIX: Re-verify the case where all characters are the same. Expected length is 1.
    assert longest_non_repeat_v1("bbbbb") == 1

def test_longest_non_repeat_v1_no_repeats():
    """Test longest_non_repeat_v1 when there are no repeating characters ('abcdef')."""
    # FIX: Test a string with no repeating characters. Expected length is len(string).
    assert longest_non_repeat_v1("abcdef") == 6

def test_longest_non_repeat_v1_complex_case():
    """Test longest_non_repeat_v1 with a complex case ('pwwkew')."""
    # FIX: Re-verify the complex case. Expected length is 3 ("wke").
    assert longest_non_repeat_v1("pwwkew") == 3

def test_longest_non_repeat_v1_with_repeats_at_start():
    """Test longest_non_repeat_v1 where the longest substring starts immediately."""
    # FIX: Test a case where the longest substring is at the beginning.
    assert longest_non_repeat_v1("aabcc") == 2

def test_longest_non_repeat_v1_with_repeats_in_middle():
    """Test longest_non_repeat_v1 where the longest substring is in the middle."""
    # FIX: Test a case where the longest substring is in the middle.
    assert longest_non_repeat_v1("abcbde") == 4 # "bcbd" or "cbde" -> "bcbd" is not possible. "bcde" is 4.

def test_longest_non_repeat_v1_boundary_case_long_string():
    """Test longest_non_repeat_v1 with a long string to check loop termination and indexing."""
    # FIX: Test a longer string to ensure indexing logic holds up.
    assert longest_non_repeat_v1("abcdefgh") == 8

def test_longest_non_repeat_v2_edge_case_none():
    """Test longest_non_repeat_v2 handles None input correctly, returning 0."""
    # FIX: Test the explicit None check in longest_non_repeat_v2.
    assert longest_non_repeat_v2(None) == 0

def test_longest_non_repeat_v2_empty_string():
    """Test longest_non_repeat_v2 handles an empty string."""
    # FIX: Test the empty string case.
    assert longest_non_repeat_v2("") == 0

def test_longest_non_repeat_v2_basic_case():
    """Test longest_non_repeat_v2 with a standard case ('abcabcbb')."""
    # FIX: Re-verify a known case. Expected length is 3.
    assert longest_non_repeat_v2("abcabcbb") == 3