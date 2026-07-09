import pytest
from source_module import contain_string

def test_contain_string_needle_found_in_middle():
    """Test case where the needle is found in the middle of the haystack."""
    haystack = "hello"
    needle = "ll"
    expected_index = 2
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_needle_found_at_start():
    """Test case where the needle is found at the beginning of the haystack."""
    haystack = "hello"
    needle = "he"
    expected_index = 0
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_needle_found_at_end():
    """Test case where the needle is found at the end of the haystack."""
    haystack = "hello"
    needle = "lo"
    expected_index = 3
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_needle_not_found():
    """Test case where the needle is not present in the haystack."""
    haystack = "aaaaa"
    needle = "bba"
    expected_index = -1
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_needle_longer_than_haystack():
    """Test case where the needle is longer than the haystack."""
    haystack = "a"
    needle = "ab"
    expected_index = -1
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_empty_needle():
    """Test case where the needle is an empty string (should return 0 based on implementation)."""
    haystack = "abc"
    needle = ""
    expected_index = 0
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_needle_equals_haystack():
    """Test case where the needle is exactly equal to the haystack."""
    haystack = "test"
    needle = "test"
    expected_index = 0
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_overlapping_match():
    """Test case for overlapping matches (should return the first occurrence)."""
    haystack = "abababa"
    needle = "aba"
    # Matches start at index 0 ("aba"baba) and index 2 (ab"aba"ba) and index 4 (abab"aba")
    expected_index = 0
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_single_character_match():
    """Test case for a single character match."""
    haystack = "abcde"
    needle = "c"
    expected_index = 2
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_empty_haystack():
    """Test case where the haystack is an empty string."""
    haystack = ""
    needle = "a"
    expected_index = -1
    assert contain_string(haystack, needle) == expected_index

def test_contain_string_both_empty():
    """Test case where both haystack and needle are empty strings."""
    haystack = ""
    needle = ""
    expected_index = 0
    assert contain_string(haystack, needle) == expected_index

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import contain_string

def test_contain_string_needle_found_in_middle():
    # FIX: This test seems to cover a middle case, ensuring the loop logic works correctly.
    # Haystack: "hello", Needle: "ll" -> Expected index 2
    assert contain_string("hello", "ll") == 2

def test_contain_string_needle_found_at_start():
    # FIX: Test case where the needle starts at index 0.
    # Haystack: "hello", Needle: "he" -> Expected index 0
    assert contain_string("hello", "he") == 0

def test_contain_string_needle_found_at_end():
    # FIX: Test case where the needle ends exactly at the end of the haystack.
    # Haystack: "hello", Needle: "lo" -> Expected index 3
    assert contain_string("hello", "lo") == 3

def test_contain_string_needle_not_found():
    # FIX: Test case where the needle does not exist in the haystack.
    # Haystack: "hello", Needle: "world" -> Expected -1
    assert contain_string("hello", "world") == -1

def test_contain_string_needle_longer_than_haystack():
    # FIX: Test case where the needle is longer than the haystack.
    # Haystack: "a", Needle: "ab" -> Expected -1 (Covering len(needle) > len(haystack) branch)
    assert contain_string("a", "ab") == -1

def test_contain_string_empty_needle():
    # FIX: Test case for the edge case where needle is empty.
    # Docstring implies: if len(needle) == 0: return 0
    assert contain_string("abc", "") == 0

def test_contain_string_needle_equals_haystack():
    # FIX: Test case where needle is exactly equal to haystack.
    # Haystack: "abc", Needle: "abc" -> Expected index 0
    assert contain_string("abc", "abc") == 0

def test_contain_string_overlapp():
    # FIX: Test case for overlapping matches.
    # Haystack: "abababa", Needle: "aba" -> Expected index 0
    assert contain_string("abababa", "aba") == 0

def test_contain_string_needle_starts_at_index_one():
    # FIX: Test case to ensure the loop correctly checks starting positions > 0.
    # Haystack: "ababa", Needle: "aba" -> Expected index 2
    assert contain_string("ababa", "aba") == 2

def test_contain_string_needle_at_last_possible_start():
    # FIX: Test case where the match starts near the end of the haystack.
    # Haystack: "mississippi", Needle: "ssi" -> Expected index 4
    assert contain_string("mississippi", "ssi") == 4

def test_contain_string_needle_at_last_possible_match():
    # FIX: Test case where the match is the very last possible substring.
    # Haystack: "abcde", Needle: "de" -> Expected index 3
    assert contain_string("abcde", "de") == 3

def test_contain_string_haystack_shorter_than_needle_but_not_too_short():
    # FIX: Test case where haystack is shorter than needle, but the initial check passes (len(needle) > len(haystack) is false)
    # This tests the loop condition where len(haystack) - i < len(needle) triggers the -1 return.
    # Haystack: "a", Needle: "aa" -> Expected -1
    assert contain_string("a", "aa") == -1

def test_contain_string_haystack_just_long_enough():
    # FIX: Test case where haystack length equals needle length.
    # Haystack: "abc", Needle: "abc" -> Expected 0
    assert contain_string("abc", "abc") == 0