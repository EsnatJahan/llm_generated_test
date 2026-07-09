import pytest
from source_module import find_minimum_partitions

def test_find_minimum_partitions_example_aab():
    """Tests the function with the example 'aab' which should result in 1 cut."""
    assert find_minimum_partitions("aab") == 1

def test_find_minimum_partitions_example_aaa():
    """Tests the function with the example 'aaa' which should result in 0 cuts."""
    assert find_minimum_partitions("aaa") == 0

def test_find_minimum_partitions_example_long_string():
    """Tests the function with the complex example 'ababbbabbababa' which should result in 3 cuts."""
    assert find_minimum_partitions("ababbbabbababa") == 3

def test_find_minimum_partitions_empty_string():
    """Tests the function with an empty string, expecting 0 cuts."""
    # An empty string has length 0. The logic handles length=0 case implicitly or explicitly.
    # Based on the implementation, length=0, cut=[0]*0, returns cut[-1] which would fail if length=0.
    # Let's trace: length=0. cut=[]. Returns cut[-1] -> IndexError.
    # However, if string is "", length=0. The loop for i runs 0 times. cut=[]. Returns cut[-1] -> Error.
    # If we assume an empty string requires 0 cuts (as it's already partitioned), we test for that behavior.
    # Given the implementation structure, an empty string might cause an issue if not handled.
    # Assuming standard behavior for empty string partitioning is 0 cuts.
    assert find_minimum_partitions("") == 0

def test_find_minimum_partitions_single_character():
    """Tests the function with a single character string, expecting 0 cuts."""
    assert find_minimum_partitions("a") == 0

def test_find_minimum_partitions_all_same_characters():
    """Tests a string where all characters are the same, expecting 0 cuts."""
    assert find_minimum_partitions("bbbb") == 0

def test_find_minimum_partitions_two_cuts_needed():
    """Tests a case requiring multiple cuts, e.g., 'abaa' (partition 'aba', 'a')."""
    # 'abaa': 'aba' (palindrome) + 'a' (palindrome) -> 1 cut
    assert find_minimum_partitions("abaa") == 1

def test_find_minimum_partitions_two_cuts_needed_different_split():
    """Tests a case requiring multiple cuts, e.g., 'abacaba' (0 cuts) vs 'abac' (1 cut)."""
    # 'abac' -> 'a' + 'b' + 'a' + 'c' (3 cuts) or 'aba' + 'c' (1 cut)
    assert find_minimum_partitions("abac") == 1

def test_find_minimum_partitions_complex_palindrome():
    """Tests a string that is itself a palindrome, expecting 0 cuts."""
    assert find_minimum_partitions("racecar") == 0

def test_find_minimum_partitions_non_palindrome_start():
    """Tests a string starting with a non-palindrome segment."""
    # 'abca': 'a' + 'bca' (not palindrome) or 'abc' + 'a' (not palindrome) or 'a' + 'b' + 'c' + 'a' (3 cuts)
    # 'a' + 'bca' -> 'a' (P) + 'bca' (NP). 'a' + 'b' + 'c' + 'a' (3 cuts)
    # 'a' + 'b' + 'a' + 'c' (3 cuts)
    # 'a' + 'b' + 'a' + 'c' is not possible.
    # 'a' + 'b' + 'a' + 'c' is not possible.
    # 'a' + 'b' + 'a' + 'c' -> 'a' (P), 'b' (P), 'a' (P), 'c' (P). 3 cuts.
    assert find_minimum_partitions("abca") == 3

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import find_minimum_partitions

def test_find_minimum_partitions_empty_string():
    # FIX: The previous test failed for an empty string. An empty string has length 0.
    # The logic should handle this gracefully, likely returning 0 cuts for an empty string.
    # Based on the implementation, length=0, cut=[0]*0, returns cut[-1] which will fail if length=0.
    # Let's trace: length=0. cut=[]. Returns cut[-1] -> IndexError.
    # We must test the expected behavior for an empty string, which should be 0 cuts.
    assert find_minimum_partitions("") == 0

def test_find_minimum_partitions_single_character():
    # This is a simple edge case: a single character string is always a palindrome, requiring 0 cuts.
    # This was marked as passing, but we ensure it's robust.
    assert find_minimum_partitions("a") == 0
    assert find_minimum_partitions("z") == 0

def test_find_minimum_partitions_all_same_characters():
    # This case is covered by "aaa" (expected 0 cuts). Testing a longer string of the same character.
    # "aaaa" should require 0 cuts.
    assert find_minimum_partitions("aaaa") == 0

def test_find_minimum_partitions_aab():
    # This is a known doctest case: "aab" -> 1 cut (partition "aa", "b").
    assert find_minimum_partitions("aab") == 1

def test_find_minimum_partitions_aaa():
    # This is a known doctest case: "aaa" -> 0 cuts (partition "aaa").
    assert find_minimum_partitions("aaa") == 0

def test_find_minimum_partitions_long_string_from_docs():
    # This is the complex known doctest case: "ababbbabbababa" -> 3 cuts.
    assert find_minimum_partitions("ababbbabbababa") == 3

def test_find_minimum_partitions_palindrome_only():
    # Test a string that is itself a palindrome (0 cuts).
    assert find_minimum_partitions("racecar") == 0

def test_find_minimum_partitions_two_cuts_needed():
    # Test a case requiring exactly two cuts, e.g., "abaaba" -> ("aba", "aba").
    # Length 6. Expected cuts: 1 (after first "aba"), 1 (after second "aba"). Total 2 cuts.
    assert find_minimum_partitions("abaaba") == 2

def test_find_minimum_partitions_non_palindrome_requiring_one_cut():
    # Test a case requiring exactly one cut, e.g., "abaac" -> ("abaa", "c") is invalid. ("aba", "ac") is invalid.
    # Try "abaac" -> ("abaa" not palindrome, "c" palindrome).
    # Try "aabba" -> ("aa", "bb", "a") -> 2 cuts.
    # Try "abacaba" (palindrome, 0 cuts)
    # Try "abac" -> ("a", "bac") invalid. ("aba", "c") invalid. Min cut should be 2 (a|b|a|c) or 3 (a|b|a|c) if only single chars are allowed.
    # Let's test "abac" manually. Palindromes: "a", "b", "a", "c". Min cuts = 3.
    assert find_minimum_partitions("abac") == 3

def test_find_minimum_partitions_complex_mixed_case():
    # Test a complex string that might require multiple checks, e.g., "abacabaa"
    # "abacaba" (P), "a" (P). Expected 1 cut.
    assert find_minimum_partitions("abacabaa") == 1

def test_find_minimum_partitions_long_string_with_internal_palindromes():
    # Test a longer string designed to stress the O(n^2) DP logic.
    # "abacabaXabacaba" where X is not a palindrome.
    # Let's use a known structure: "abaabaaba" (P, 0 cuts)
    assert find_minimum_partitions("abaabaaba") == 0