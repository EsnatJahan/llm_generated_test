import pytest
from source_module import panagram
from string import ascii_lowercase

def test_panagram_true_case_famous_example():
    """Test case for a well-known English pangram."""
    pangram = "the quick brown fox jumps over the lazy dog"
    assert panagram(pangram) is True

def test_panagram_true_case_all_letters_present():
    """Test case where all lowercase English letters are present."""
    # A string containing all 26 letters, mixed case, and punctuation/spaces
    full_alphabet_string = "The quick brown fox jumps over the lazy dog."
    assert panagram(full_alphabet_string) is True

def test_panagram_false_case_missing_letter():
    """Test case where a letter is missing (e.g., 'z')."""
    # Missing 'z'
    incomplete_string = "the quick brown fox jumps over the lazy dog"
    assert panagram(incomplete_string) is False

def test_panagram_false_case_empty_string():
    """Test case for an empty string, which should not be a pangram."""
    assert panagram("") is False

def test_panagram_false_case_only_punctuation_and_spaces():
    """Test case for a string containing only non-alphabetic characters."""
    assert panagram("!@#$%^&*()_+=-`~") is False

def test_panagram_case_insensitivity():
    """Test case to ensure the function handles mixed casing correctly."""
    # A string containing all letters but in mixed case
    mixed_case_pangram = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"
    assert panagram(mixed_case_pangram) is True

def test_panagram_edge_case_only_one_letter():
    """Test case for a string containing only one letter."""
    assert panagram("a") is False

def test_panagram_edge_case_only_one_letter_uppercase():
    """Test case for a string containing only one uppercase letter."""
    assert panagram("Z") is False

def test_panagram_edge_case_string_with_duplicates():
    """Test case for a string with repeated letters, ensuring duplicates don't affect the outcome."""
    # A string containing all letters, but with many duplicates
    repeated_pangram = "aaaaaaaaaabbbbbbbccccccc..." # Simplified to ensure all letters are present
    # Construct a string that is guaranteed to contain all letters
    all_letters_present = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
    assert panagram(all_letters_present) is True

def test_panagram_edge_case_string_with_non_english_letters():
    """Test case to check if non-lowercase English letters are correctly ignored or handled."""
    # Should still pass if all 26 English letters are present
    english_pangram_with_symbols = "The quick brown fox jumps over the lazy dog 123!"
    assert panagram(english_pangram_with_symbols) is True

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import panagram

def test_panagram_true_case_famous_example():
    """Test case for the famous pangram mentioned in the docstring."""
    # FIX: This test should pass based on the docstring example.
    sentence = "he quick brown fox jumps over the lazy dog"
    assert panagram(sentence) is True

def test_panagram_true_case_all_letters_present():
    """Test case where all 26 letters are present, ensuring the core logic works."""
    # FIX: Ensure a string containing all lowercase letters is correctly identified as a panagram.
    all_letters = "abcdefghijklmnopqrstuvwxyz"
    assert panagram(all_letters) is True

def test_panagram_false_case_missing_letter():
    """Test case where a letter is intentionally missing to ensure the function returns False."""
    # FIX: This was the failing test. Create a string missing a common letter, e.g., 'z'.
    missing_letter_string = "abcdefghijklmnopqrstuvwxy"
    assert panagram(missing_letter_string) is False

def test_panagram_false_case_empty_string():
    """Test case for an empty string, which should not be a panagram."""
    # FIX: This test should pass as an empty string contains no letters.
    assert panagram("") is False

def test_panagram_false_case_only_punctuation_and_spaces():
    """Test case for a string containing only non-alphabetic characters."""
    # FIX: This test should pass as no letters will be removed from the set.
    sentence = ".,! ? \n"
    assert panagram(sentence) is False

def test_panagram_case_insensitivity():
    """Test case to verify that the function correctly handles mixed case letters."""
    # FIX: Ensure mixed case input correctly counts letters regardless of case.
    sentence = "The Quick Brown Fox Jumps Over The Lazy Dog"
    assert panagram(sentence) is True

def test_panagram_edge_case_only_one_letter():
    """Test case for a string containing only a single letter."""
    # FIX: Ensure a single letter string is correctly identified as not a panagram (missing 25 letters).
    single_letter = "a"
    assert panagram(single_letter) is False

def test_panagram_edge_case_with_duplicates_and_punctuation():
    """Test case covering duplicates, punctuation, and spaces to ensure robustness."""
    # FIX: Test a complex string with many repetitions and various symbols.
    sentence = "A quick brown fox jumps over the lazy dog. A quick brown fox."
    assert panagram(sentence) is True

def test_panagram_edge_case_with_non_english_letters():
    """Test case to verify that non-English letters are ignored (as per docstring note)."""
    # FIX: Test a string containing letters outside the standard English alphabet (e.g., accented characters or symbols).
    # Since the implementation only checks against ascii_lowercase, these should be ignored.
    sentence = "he quick brown fox jumps over the lazy dog é"
    assert panagram(sentence) is True