import pytest
from source_module import check_pangram

def test_check_pangram_is_true_for_perfect_pangram():
    """Test case for a string that is a perfect pangram (contains all 26 letters)."""
    pangram = "abcdefghijklmnopqrstuvwxyz"
    assert check_pangram(pangram) is True

def test_check_pangram_is_true_for_pangram_with_mixed_case():
    """Test case for a pangram with mixed casing."""
    pangram_mixed_case = "The quick brown fox jumps over the lazy dog"
    assert check_pangram(pangram_mixed_case) is True

def test_check_pangram_is_true_for_pangram_with_extra_characters():
    """Test case for a pangram containing punctuation and numbers."""
    pangram_with_extras = "abcdefghijklmnopqrstuvwxyz123!@#"
    assert check_pangram(pangram_with_extras) is True

def test_check_pangram_is_false_missing_one_letter():
    """Test case for a string missing one letter (e.g., missing 'z')."""
    not_pangram = "abcdefghijklmnopqrstuvwxy"
    assert check_pangram(not_pangram) is False

def test_check_pangram_is_false_missing_multiple_letters():
    """Test case for a string missing several letters."""
    not_pangram = "abcde"
    assert check_pangram(not_pangram) is False

def test_check_pangram_is_false_empty_string():
    """Test case for an empty string, which cannot be a pangram."""
    assert check_pangram("") is False

def test_check_pangram_is_false_string_with_only_spaces():
    """Test case for a string containing only spaces."""
    assert check_pangram("   ") is False

def test_check_pangram_is_false_string_with_only_numbers():
    """Test case for a string containing only numbers."""
    assert check_pangram("1234567890") is False

def test_check_pangram_is_false_string_with_only_symbols():
    """Test case for a string containing only symbols."""
    assert check_pangram("!@#$%^&*()") is False

def test_check_pangram_is_false_string_with_only_lowercase_but_incomplete():
    """Test case for a string that is all lowercase but incomplete."""
    not_pangram = "abcde"
    assert check_pangram(not_pangram) is False