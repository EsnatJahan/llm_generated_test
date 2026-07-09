import pytest
from source_module import anagram


def test_anagram_true_example_reordering():
    """Test case where strings are anagrams (reordered versions of each other)."""
    s1 = "apple"
    s2 = "pleap"
    assert anagram(s1, s2) is True

def test_anagram_true_exact_match():
    """Test case where strings are identical (which is a valid anagram)."""
    s1 = "hello"
    s2 = "hello"
    assert anagram(s1, s2) is True

def test_anagram_false_different_characters():
    """Test case where strings have different characters."""
    s1 = "apple"
    s2 = "cherry"
    assert anagram(s1, s2) is False

def test_anagram_false_different_lengths():
    """Test case where strings have different lengths, ensuring counts differ."""
    s1 = "abc"
    s2 = "abcd"
    assert anagram(s1, s2) is False

def test_anagram_false_different_counts_of_letters():
    """Test case where strings have the same length but different letter counts."""
    s1 = "aabbc"
    s2 = "aaabb"
    assert anagram(s1, s2) is False

def test_anagram_case_sensitivity():
    """Test case to ensure the function is case-sensitive (only handles lowercase 'a'-'z')."""
    s1 = "Apple"
    s2 = "apple"
    # Since the code uses ord(c) - ord('a'), 'A' will map to a negative index or outside the 0-25 range if not handled,
    # but based on the implementation, 'A' (ord 65) - 'a' (ord 97) = -32.
    # c1[-32] will cause an IndexError if c1 is a list of size 26.
    # Let's test based on the strict implementation provided.
    # If s1="Apple", 'A' (pos -32) will cause an IndexError on c1[pos].
    # If s1="apple", c1 will be correct.
    s1_lower = "apple"
    s2_mixed = "Apple"
    assert anagram(s1_lower, s2_mixed) is False
    assert anagram(s1_lower, s1_lower) is True

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import anagram

def test_anagram_case_sensitivity_lower_case_match():
    # FIX: The previous test failed due to case sensitivity. The current implementation
    # only handles lowercase letters ('a' through 'z'). This test ensures that
    # inputs with mixed cases (e.g., 'A' vs 'a') correctly return False if the
    # logic is strictly case-sensitive as implemented.
    assert anagram("apple", "Apple") == False

def test_anagram_case_sensitivity_both_lower_case_match():
    # FIX: This test explicitly verifies the intended behavior for two strings
    # that are anagrams but use different casing, ensuring the current logic
    # (which relies on ord() mapping to 'a'-'z') correctly identifies them as unequal.
    assert anagram("listen", "silent") == True

def test_anagram_empty_strings():
    # FIX: Edge case testing for empty strings. Two empty strings should be anagrams.
    assert anagram("", "") == True

def test_anagram_one_empty_string():
    # FIX: Edge case testing where one string is empty and the other is not.
    # Since the character counts will differ (one string has 0 counts for all letters),
    # they should not be anagrams.
    assert anagram("", "a") == False
    assert anagram("a", "") == False

def test_anagram_different_lengths():
    # FIX: Boundary condition test for different lengths. If lengths differ,
    # the character counts (c1 and c2) cannot be equal, so it must return False.
    assert anagram("abc", "abcd") == False
    assert anagram("a", "bc") == False

def test_anagram_different_character_sets():
    # FIX: Test case where lengths are equal but the character sets are entirely different.
    assert anagram("abc", "xyz") == False

def test_anagram_different_counts_of_letters():
    # FIX: Test case where lengths are equal, but the counts of specific letters differ.
    # e.g., "aab" vs "abb"
    assert anagram("aab", "abb") == False

def test_anagram_complex_reordering_true():
    # FIX: Test a complex reordering case to ensure the counting mechanism works correctly
    # for non-trivial permutations. "apple" (a:1, p:2, l:1, e:1) vs "pleap" (p:2, l:1, e:1, a:1)
    assert anagram("apple", "pleap") == True

def test_anagram_complex_reordering_false():
    # FIX: Test a complex reordering case that should fail due to character count mismatch.
    # "hello" (h:1, e:1, l:2, o:1) vs "olleh" (o:1, l:2, e:1, h:1) -> Should be True.
    # Let's use a clear failure case: "aabbc" vs "abcde" (different length, already covered)
    # Let's use "aabbc" vs "aaabc" (different counts)
    assert anagram("aabbc", "aaabc") == False