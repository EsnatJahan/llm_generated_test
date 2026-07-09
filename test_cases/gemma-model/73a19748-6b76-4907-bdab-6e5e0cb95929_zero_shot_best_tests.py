import pytest
from source_module import recursive_match, dp_match

def test_recursive_match_basic_match():
    """Tests recursive_match for a simple successful match."""
    assert recursive_match('abc', 'a.c') is True

def test_recursive_match_match_with_zero_or_more_star():
    """Tests recursive_match where '*' matches zero or more characters."""
    assert recursive_match('abc', 'a.c*') is True
    assert recursive_match('aa', '.*') is True

def test_recursive_match_complex_match_with_star_at_end():
    """Tests recursive_match with a pattern ending in a star."""
    assert recursive_match('abc', 'af*.c') is True

def test_recursive_match_mismatch_due_to_extra_character():
    """Tests recursive_match where the pattern requires a character that is missing."""
    assert recursive_match('abc', 'a.c*d') is False

def test_recursive_match_empty_text_and_empty_pattern():
    """Tests recursive_match with empty text and empty pattern."""
    # Based on logic: if not pattern: return not text. If text="", pattern="", returns True.
    assert recursive_match('', '') is True

def test_recursive_match_empty_text_and_pattern_with_star():
    """Tests recursive_match with empty text and pattern like 'a*'."""
    # If text="", pattern='a*', recursive_match('', 'a*') -> recursive_match('', 'a') or recursive_match('', '')
    # recursive_match('', 'a') -> False
    # recursive_match('', '') -> True
    assert recursive_match('', 'a*') is True

def test_recursive_match_empty_pattern_non_empty_text():
    """Tests recursive_match when pattern is empty but text is not."""
    # If not pattern: return not text. If text="a", pattern="", returns False.
    assert recursive_match('a', '') is False

def test_recursive_match_empty_text_and_non_empty_pattern():
    """Tests recursive_match when text is empty and pattern is not empty."""
    # If text="", pattern="a", returns False.
    assert recursive_match('', 'a') is False

def test_recursive_match_simple_mismatch():
    """Tests recursive_match for a clear mismatch."""
    assert recursive_match('abcd', 'a.c') is False

def test_recursive_match_pattern_only_star():
    """Tests recursive_match with only a star pattern."""
    assert recursive_match('abc', '*') is True
    assert recursive_match('', '*') is True
    assert recursive_match('a', '*') is True

def test_recursive_match_pattern_starts_with_star():
    """Tests recursive_match where pattern starts with a star (e.g., '.*')."""
    assert recursive_match('aa', '.*') is True
    assert recursive_match('ab', '.*') is True
    assert recursive_match('a', '.*') is True

def test_dp_match_basic_match():
    """Tests dp_match for a simple successful match."""
    assert dp_match('abc', 'a.c') is True

def test_dp_match_match_with_zero_or_more_star():
    """Tests dp_match where '*' matches zero or more characters."""
    assert dp_match('abc', 'a.c*') is True
    assert dp_match('aa', '.*') is True

def test_dp_match_complex_match_with_star_at_end():
    """Tests dp_match with a complex pattern involving a star."""
    assert dp_match('abc', 'af*.c') is True

def test_dp_match_mismatch_due_to_extra_character():
    """Tests dp_match where the pattern requires a character that is missing."""
    assert dp_match('abc', 'a.c*d') is False

def test_dp_match_empty_text_and_empty_pattern():
    """Tests dp_match with empty text and empty pattern."""
    assert dp_match('', '') is True

def test_dp_match_empty_text_and_pattern_with_star():
    """Tests dp_match with empty text and pattern like 'a*'."""
    # dp_match('', 'a*') -> dp[0][2] = pattern[1]=='