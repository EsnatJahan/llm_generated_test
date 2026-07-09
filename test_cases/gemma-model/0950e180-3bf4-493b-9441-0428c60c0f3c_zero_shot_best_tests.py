import pytest
from source_module import is_match

def test_is_match_empty_strings():
    """Test case for matching two empty strings."""
    assert is_match("", "") is True

def test_is_match_mismatch_length():
    """Test case where string length is greater than pattern length and no '*' is present."""
    assert is_match("aa", "a") is False

def test_is_match_exact_match():
    """Test case where string exactly matches the pattern."""
    assert is_match("abc", "abc") is True

def test_is_match_pattern_starts_with_star():
    """Test case where pattern starts with a star."""
    assert is_match("abc", "a*") is True

def test_is_match_pattern_ends_with_star():
    """Test case where pattern ends with a star."""
    assert is_match("abc", "*c") is True

def test_is_match_pattern_starts_with_star_and_ends_with_star():
    """Test case involving multiple stars at the beginning and end."""
    assert is_match("abc", "*a*") is True

def test_is_match_pattern_with_wildcards_single_char():
    """Test case using '?' wildcard."""
    assert is_match("abc", "?b?") is True

def test_is_match_pattern_with_wildcard_star_and_question():
    """Test case using '*' and '?' wildcard."""
    assert is_match("abc", "*?") is True

def test_is_match_pattern_with_star_and_specific_char():
    """Test case where '*' matches a sequence and a specific character follows."""
    assert is_match("abc", "a*d") is False

def test_is_match_pattern_with_star_and_specific_char_mismatch():
    """Test case where '*' matches but the subsequent character does not match."""
    assert is_match("abc", "a*c?") is False

def test_is_match_complex_pattern_long_string():
    """Test case with a longer string and a complex pattern."""
    # Based on doctest: is_match('baaabab','*****ba*****ba') -> False
    assert is_match('baaabab', '*****ba*****ba') is False

def test_is_match_complex_pattern_successful_match():
    """Test case with a longer string and a pattern that results in a match."""
    # Based on doctest: is_match('baaabab','*****ba*****ab') -> True
    assert is_match('baaabab', '*****ba*****ab') is True

def test_is_match_pattern_only_star():
    """Test case where the pattern is only a star."""
    assert is_match("aa", "*") is True

def test_is_match_string_longer_than_pattern_with_star():
    """Test case where string is longer than pattern but pattern contains a star."""
    assert is_match("aa", "*") is True

def test_is_match_string_longer_than_pattern_no_star():
    """Test case where string is longer than pattern and no star is present (should fail)."""
    assert is_match("abc", "ab") is False