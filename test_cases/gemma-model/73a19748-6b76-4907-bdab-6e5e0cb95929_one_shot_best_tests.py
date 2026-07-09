import pytest
from source_module import recursive_match, dp_match

def test_recursive_match_basic_match():
    """Tests a simple successful match case."""
    assert recursive_match('abc', 'a.c') is True

def test_recursive_match_match_with_star_zero_or_more():
    """Tests a match where '*' matches zero occurrences."""
    assert recursive_match('abc', 'a.c*') is True

def test_recursive_match_match_with_star_one_or_more():
    """Tests a match where '*' matches one or more occurrences."""
    assert recursive_match('abc', 'af*.c') is True

def test_recursive_match_mismatch_due_to_extra_char():
    """Tests a case where the pattern requires a character that is not present."""
    assert recursive_match('abc', 'a.c*d') is False

def test_recursive_match_wildcard_zero_or_more_on_start():
    """Tests the '.*' pattern matching multiple characters."""
    assert recursive_match('aa', '.*') is True

def test_recursive_match_empty_text_and_pattern():
    """Tests matching empty text against an empty pattern."""
    assert recursive_match('', '') is True

def test_recursive_match_empty_text_with_star_pattern():
    """Tests matching empty text against a pattern ending in '*'."""
    # Based on logic: if not text: return pattern[-1] == "*" and recursive_match(text, pattern[:-2])
    # If pattern is 'a*', text is '', it should match.
    assert recursive_match('', 'a*') is True
    assert recursive_match('', 'a.b*') is False

def test_recursive_match_empty_pattern_with_text():
    """Tests matching any text against an empty pattern."""
    # If not pattern: return not text
    assert recursive_match('abc', '') is False
    assert recursive_match('', '') is True

def test_recursive_match_pattern_only_star():
    """Tests pattern consisting only of '*'."""
    assert recursive_match('abc', '*') is True
    assert recursive_match('', '*') is True

def test_recursive_match_pattern_with_dot_only():
    """Tests pattern consisting only of '.' characters."""
    assert recursive_match('abc', '...') is True
    assert recursive_match('ab', '...') is False

def test_recursive_match_mismatch_different_end_char():
    """Tests a mismatch where the last characters don't align."""
    assert recursive_match('abcd', 'a.c') is False

def test_dp_match_basic_match():
    """Tests a simple successful match using dp_match."""
    assert dp_match('abc', 'a.c') is True

def test_dp_match_match_with_star_one_or_more():
    """Tests a match where '*' matches one or more occurrences using dp_match."""
    assert dp_match('abc', 'af*.c') is True

def test_dp_match_match_with_star_zero_or_more():
    """Tests a match where '*' matches zero or more occurrences using dp_match."""
    assert dp_match('aa', '.*') is True

def test_dp_match_mismatch_due_to_extra_char():
    """Tests a case where the pattern requires a character that is not present."""
    assert dp_match('abc', 'a.c*d') is False

def test_dp_match_empty_text_and_pattern():
    """Tests matching empty text against an empty pattern."""
    assert dp_match('', '') is True

def test_dp_match_empty_text_with_star_pattern():
    """Tests matching empty text against a pattern ending in '*'."""
    assert dp_match('', 'a*') is True
    assert dp_match('', 'a.b*') is False

def test_dp_match_empty_pattern_with_text():
    """Tests matching any text against an empty pattern."""
    assert dp_match('abc', '') is False