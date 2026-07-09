import pytest
from source_module import first_unique_char

def test_first_unique_char_example_one():
    """Test case based on the first example in the docstring: 'leetcode' should return 0."""
    s = "leetcode"
    # 'l' is unique at index 0
    assert first_unique_char(s) == 0

def test_first_unique_char_example_two():
    """Test case based on the second example in the docstring: 'loveleetcode' should return 2."""
    s = "loveleetcode"
    # l: repeats, o: repeats, v: unique at index 2
    assert first_unique_char(s) == 2

def test_first_unique_char_single_character():
    """Test case for a string with a single character."""
    s = "a"
    assert first_unique_char(s) == 0

def test_first_unique_char_all_same_characters():
    """Test case where all characters are the same (should return -1)."""
    s = "aaaaa"
    assert first_unique_char(s) == -1

def test_first_unique_char_all_unique():
    """Test case where all characters are unique (should return the first index, 0)."""
    s = "abcde"
    assert first_unique_char(s) == 0

def test_first_unique_char_unique_at_end():
    """Test case where the first unique character is at the end."""
    s = "aabbc"
    # 'c' is unique at index 4
    assert first_unique_char(s) == 4

def test_first_unique_char_unique_at_start_after_duplicates():
    """Test case where the first unique character appears after initial duplicates."""
    s = "abbcde"
    # 'c' is the first unique character
    assert first_unique_char(s) == 2

def test_first_unique_char_no_unique_character():
    """Test case where no unique character exists (all characters repeat)."""
    s = "aabbcc"
    assert first_unique_char(s) == -1

def test_first_unique_char_empty_string():
    """Test case for an empty string (edge case)."""
    s = ""
    # len(s) == 0. The code handles len(s) == 1 explicitly.
    # For len(s) == 0, the loop range(0) is empty, and it returns -1.
    assert first_unique_char(s) == -1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import first_unique_char

def test_first_unique_char_example_one():
    """Test case based on the docstring example: 'leetcode' should return 0."""
    # FIX: This test is kept as it passed previously, ensuring the core logic handles the standard case.
    assert first_unique_char("leetcode") == 0

def test_first_unique_char_example_two():
    """Test case based on the docstring example: 'loveleetcode' should return 2."""
    # FIX: This test is kept as it passed previously, ensuring the logic handles duplicates correctly.
    assert first_unique_char("loveleetcode") == 2

def test_first_unique_char_single_character():
    """Test case for the edge case where the string has only one character."""
    # FIX: This test is kept as it passed previously, covering the base case handled by the initial check.
    assert first_unique_char("a") == 0

def test_first_unique_char_all_same_characters():
    """Test case where all characters are the same (should return -1)."""
    # FIX: This test is kept as it passed previously, ensuring the loop correctly fails to find a unique character.
    assert first_unique_char("aaaaa") == -1

def test_first_unique_char_all_unique():
    """Test case where all characters are unique (should return 0)."""
    # FIX: This test is kept as it passed previously, ensuring the logic correctly identifies the first character.
    assert first_unique_char("abcde") == 0

def test_first_unique_char_unique_at_end():
    """Test case where the unique character is at the very end."""
    # FIX: This test is kept as it passed previously, ensuring the logic handles the last index correctly.
    assert first_unique_char("aaabbc") == 5

def test_first_unique_char_unique_at_start_after_duplicates():
    """
    FIX: This test was previously failing. It checks a case where the first character is duplicated,
    and the unique character appears later.
    Input: "abbcde" -> 'c' is at index 2.
    """
    assert first_unique_char("abbcde") == 2

def test_first_unique_char_no_unique_character():
    """
    FIX: New edge case. Test a string where every character repeats (should return -1).
    Input: "aabbcc"
    """
    assert first_unique_char("aabbcc") == -1

def test_first_unique_char_empty_string():
    """
    FIX: New edge case. Test an empty string. The length check handles this implicitly,
    but we test explicitly for robustness.
    """
    assert first_unique_char("") == -1

def test_first_unique_char_with_mixed_case():
    """
    FIX: New edge case. Test string with mixed case. The logic should treat 'a' and 'A' as distinct characters.
    Input: "aAbB" -> 'a' is unique at index 0.
    """
    assert first_unique_char("aAbB") == 0

def test_first_unique_char_long_string_with_unique_at_end():
    """
    FIX: New robustness test. A longer string with many duplicates, ensuring the inner loop check works correctly.
    Input: "aabbccddeeffg" -> 'g' is at index 11.
    """
    assert first_unique_char("aabbccddeeffg") == 11

def test_first_unique_char_long_string_no_unique():
    """
    FIX: New robustness test. A long string where no unique character exists.
    Input: "abababab"
    """
    assert first_unique_char("abababab") == -1