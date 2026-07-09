import pytest
from source_module import contain_string

def test_normal_case_found():
    """Test case where the needle is found in the middle of the haystack."""
    haystack = "hello"
    needle = "ll"
    expected = 2
    assert contain_string(haystack, needle) == expected

def test_normal_case_found_at_start():
    """Test case where the needle is found at the beginning of the haystack."""
    haystack = "llworld"
    needle = "ll"
    expected = 0
    assert contain_string(haystack, needle) == expected

def test_normal_case_found_at_end():
    """Test case where the needle is found at the end of the haystack."""
    haystack = "hello"
    needle = "lo"
    expected = 3
    assert contain_string(haystack, needle) == expected

def test_normal_case_not_found():
    """Test case where the needle is not present in the haystack."""
    haystack = "hello"
    needle = "world"
    expected = -1
    assert contain_string(haystack, needle) == expected

def test_edge_case_empty_needle():
    """Test case where the needle is an empty string (should return 0 based on logic)."""
    haystack = "abc"
    needle = ""
    expected = 0
    assert contain_string(haystack, needle) == expected

def test_edge_case_needle_longer_than_haystack():
    """Test case where the needle is longer than the haystack."""
    haystack = "a"
    needle = "ab"
    expected = -1
    assert contain_string(haystack, needle) == expected

def test_edge_case_needle_equals_haystack():
    """Test case where the needle is exactly equal to the haystack."""
    haystack = "test"
    needle = "test"
    expected = 0
    assert contain_string(haystack, needle) == expected

def test_edge_case_overlapping_match_first_occurrence():
    """Test case to ensure the first occurrence is returned when overlaps are possible."""
    haystack = "abababa"
    needle = "aba"
    # Matches at index 0 ("aba"baba)
    expected = 0
    assert contain_string(haystack, needle) == expected

def test_edge_case_multiple_occurrences_first_is_returned():
    """Test case to ensure the very first occurrence is returned when multiple exist."""
    haystack = "aaaaa"
    needle = "aa"
    # Matches at index 0, 1, 2, 3
    expected = 0
    assert contain_string(haystack, needle) == expected

def test_edge_case_needle_at_boundary_just_before_end():
    """Test case where the match ends exactly at the end of the haystack."""
    haystack = "abcde"
    needle = "cde"
    expected = 2
    assert contain_string(haystack, needle) == expected

def test_edge_case_needle_at_boundary_just_after_start():
    """Test case where the match starts exactly at the beginning of the haystack."""
    haystack = "abcde"
    needle = "abc"
    expected = 0
    assert contain_string(haystack, needle) == expected

def test_edge_case_haystack_empty_and_needle_non_empty():
    """Test case where the haystack is empty and the needle is not."""
    haystack = ""
    needle = "a"
    expected = -1
    assert contain_string(haystack, needle) == expected

def test_edge_case_both_empty():
    """Test case where both haystack and needle are empty."""
    haystack = ""
    needle = ""
    expected = 0
    assert contain_string(haystack, needle) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import contain_string

def test_normal_case_found(tmp_path):
    """Test case where the needle is found in the middle of the haystack."""
    # FIX: This test case is likely already covered, but we ensure a standard middle case is tested.
    haystack = "hello"
    needle = "ll"
    assert contain_string(haystack, needle) == 2

def test_normal_case_found_at_start(tmp_path):
    """Test case where the needle is found at the very beginning of the haystack."""
    # FIX: This test case is likely already covered, but we ensure a start case is tested.
    haystack = "hello"
    needle = "he"
    assert contain_string(haystack, needle) == 0

def test_normal_case_found_at_end(tmp_path):
    """Test case where the needle is found at the very end of the haystack."""
    # FIX: This test case is likely already covered, but we ensure an end case is tested.
    haystack = "hello"
    needle = "lo"
    assert contain_string(haystack, needle) == 3

def test_normal_case_not_found(tmp_path):
    """Test case where the needle is not present in the haystack."""
    # FIX: This test case is likely already covered, but we ensure a clear non-match is tested.
    haystack = "hello"
    needle = "world"
    assert contain_string(haystack, needle) == -1

def test_edge_case_empty_needle(tmp_path):
    """Test case for the edge case where the needle is an empty string (should return 0)."""
    # FIX: This case tests the first conditional branch: if len(needle) == 0: return 0
    haystack = "abc"
    needle = ""
    assert contain_string(haystack, needle) == 0

def test_edge_case_needle_longer_than_haystack(tmp_path):
    """Test case for the edge case where the needle is longer than the haystack (should return -1)."""
    # FIX: This case tests the second conditional branch: if len(needle) > len(haystack): return -1
    haystack = "a"
    needle = "ab"
    assert contain_string(haystack, needle) == -1

def test_edge_case_needle_equals_haystack(tmp_path):
    """Test case where the needle is exactly equal to the haystack."""
    # FIX: This case tests when the loop should find a match at index 0.
    haystack = "test"
    needle = "test"
    assert contain_string(haystack, needle) == 0

# --- New Tests to Cover Missing Logic/Branches ---

def test_branch_condition_early_exit_due_to_length_check(tmp_path):
    """
    FIX: Test the internal check inside the loop: if len(haystack) - i < len(needle): return -1.
    This tests the boundary condition where the remaining part of haystack is too short.
    """
    # Setup: haystack="abc", needle="abcd" (already covered by length check, but testing loop boundary)
    # Let's use a case where the loop condition triggers early.
    haystack = "abc"
    needle = "bc"
    # i=0: haystack[0:2] = "ab" != "bc"
    # i=1: len(haystack) - i = 3 - 1 = 2. len(needle) = 2. 2 < 2 is False. haystack[1:3] = "bc" == "bc". Returns 1.
    assert contain_string(haystack, needle) == 1

    # Let's force the early exit condition:
    haystack_short = "a"
    needle_long = "abc"
    # i=0: len(haystack_short) - i = 1. len(needle_long) = 3. 1 < 3 is True. Should return -1 immediately.
    assert contain_string(haystack_short, needle_long) == -1