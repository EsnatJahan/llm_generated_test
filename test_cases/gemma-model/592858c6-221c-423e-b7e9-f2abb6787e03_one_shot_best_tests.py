import pytest
from source_module import check_pangram


def test_check_pangram_true_case():
    """Test case for a string that is a pangram."""
    pangram = "the quick brown fox jumps over the lazy dog"
    assert check_pangram(pangram) is True

def test_check_pangram_case_insensitivity():
    """Test case to ensure the check is case-insensitive."""
    pangram_mixed_case = "The quick brown fox jumps over the lazy dog"
    assert check_pangram(pangram_mixed_case) is True

def test_check_pangram_missing_letter():
    """Test case for a string missing a letter (e.g., 'z')."""
    not_pangram = "the quick brown fox jumps over the lazy dog except z"
    assert check_pangram(not_pangram) is False

def test_check_pangram_empty_string():
    """Test case for an empty string, which cannot be a pangram."""
    assert check_pangram("") is False

def test_check_pangram_short_string():
    """Test case for a very short string that is not a pangram."""
    assert check_pangram("abc") is False

def test_check_pangram_only_lowercase():
    """Test case for a string containing only lowercase letters but missing some."""
    not_pangram = "abcdefghijklmnopqrstuvwxy"
    assert check_pangram(not_pangram) is False

def test_check_pangram_pangram_with_punctuation_and_numbers():
    """Test case for a string containing punctuation and numbers, ensuring only letters matter."""
    # A pangram containing various characters
    pangram_with_noise = "The quick brown fox jumps over the lazy dog 123!"
    assert check_pangram(pangram_with_noise) is True

def test_check_pangram_string_with_only_one_letter():
    """Test case for a string with only one letter."""
    assert check_pangram("a") is False

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import check_pangram

def test_check_pangram_missing_letter():
    # FIX: This test failed previously. I will create a string that is missing a specific letter
    # to ensure the function correctly returns False.
    # The alphabet is 'a' through 'z'. I will omit 'z'.
    input_string = "abcdefghijklmnopqrstuvwxy"
    assert check_pangram(input_string) is False

def test_check_pangram_empty_string():
    # This test passed, but I will re-verify the behavior for an empty string.
    # An empty string definitely cannot contain all 26 letters.
    assert check_pangram("") is False

def test_check_pangram_only_non_alphabetic_characters():
    # FIX: Test case where the input string contains only numbers and symbols,
    # ensuring it correctly returns False as it lacks all letters.
    input_string = "12345!@#$%^&*()_+=-`~"
    assert check_pangram(input_string) is False

def test_check_pangram_pangram_with_punctuation_and_numbers():
    # This test passed previously, but I will ensure it covers a complex mix
    # of case, punctuation, and numbers to confirm robustness.
    pangram = "The quick brown fox jumps over the lazy dog 123"
    assert check_pangram(pangram) is True

def test_check_pangram_case_insensitivity_mixed_case():
    # This test passed previously, but I will explicitly test a string where
    # all letters are mixed case to confirm the .lower() call works as expected.
    pangram = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    assert check_pangram(pangram) is True

def test_check_pangram_boundary_case_just_under_pangram():
    # FIX: Test a string that contains 25 unique letters but is missing one (e.g., 'z').
    # This checks the boundary condition where the function should return False.
    input_string = "abcdefghijklmnopqrstuvwxy"
    assert check_pangram(input_string) is False

def test_check_pangram_boundary_case_just_over_pangram():
    # FIX: Test a string that contains all 26 letters plus extra characters.
    # This confirms that extra characters do not cause issues and the result is True.
    pangram = "abcdefghijklmnopqrstuvwxyz!@#$"
    assert check_pangram(pangram) is True

def test_check_pangram_with_repeated_letters():
    # FIX: Test a string that is a pangram but contains many repeated letters.
    # This ensures the check logic (checking for presence, not count) remains correct.
    pangram = "aaaaaaaaaabbbbbbbcccccccdeeeeefffffggggghhhhhhiiiiiijjjjjkkkkkllllooooooppppqqqqrrsstttuuuuvvvvwwwwwxxxyyzzz"
    assert check_pangram(pangram) is True

def test_check_pangram_with_unicode_characters():
    # FIX: Although the implementation only checks against 'a'-'z', this tests
    # if non-ASCII characters are ignored correctly (they should be ignored as they
    # won't match any character in the 'alphabet').
    # We use a string that contains only standard ASCII letters and some non-ASCII.
    pangram = "abcdefghijklmnopqrstuvwxyzñéü"
    assert check_pangram(pangram) is False # Should fail because 'z' is missing

def test_check_pangram_with_only_one_letter():
    # FIX: Test the absolute minimum case: a string with only one letter.
    input_string = "a"
    assert check_pangram(input_string) is False