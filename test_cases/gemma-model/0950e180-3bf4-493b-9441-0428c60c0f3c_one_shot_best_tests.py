import pytest
from source_module import is_match

def test_is_match_empty_strings():
    """Tests matching with two empty strings."""
    assert is_match("", "") is True

def test_is_match_exact_match():
    """Tests matching when string and pattern are identical."""
    assert is_match("abc", "abc") is True

def test_is_match_mismatch_length():
    """Tests mismatch where string is shorter than pattern (and no '*' involved)."""
    assert is_match("aa", "a") is False

def test_is_match_mismatch_exact_chars():
    """Tests mismatch where characters don't match."""
    assert is_match("ab", "ac") is False

def test_is_match_wildcard_question_mark():
    """Tests '?' matching a single character."""
    assert is_match("abc", "?bc") is True
    assert is_match("abc", "a?c") is True
    assert is_match("abc", "a?c") is True

def test_is_match_wildcard_asterisk_start():
    """Tests '*' matching the start of the string."""
    assert is_match("abc", "*abc") is True
    assert is_match("abc", "**abc") is True

def test_is_match_wildcard_asterisk_end():
    """Tests '*' matching the end of the string."""
    assert is_match("abc", "abc*") is True
    assert is_match("abc", "*abc") is True

def test_is_match_wildcard_asterisk_middle():
    """Tests '*' matching a sequence in the middle."""
    assert is_match("abc", "a*c") is True
    assert is_match("abc", "*bc") is True
    assert is_match("abc", "a*b*c") is True

def test_is_match_wildcard_star_only():
    """Tests '*' matching the entire string."""
    assert is_match("aa", "*") is True
    assert is_match("", "*") is True

def test_is_match_complex_pattern_true_case_1():
    """Tests a complex case derived from doctests: is_match('baaabab','*****ba*****ab') == True"""
    string = 'baaabab'
    pattern = '*****ba*****ab'
    assert is_match(string, pattern) is True

def test_is_match_complex_pattern_true_case_2():
    """Tests another complex case derived from doctests: is_match('baaabab','*****ba*****ba') == False"""
    string = 'baaabab'
    pattern = '*****ba*****ba'
    assert is_match(string, pattern) is False

def test_is_match_complex_pattern_false_case_1():
    """Tests a complex case derived from doctests: is_match('abc', 'a*d') == False"""
    assert is_match("abc", "a*d") is False

def test_is_match_complex_pattern_false_case_2():
    """Tests a complex case derived from doctests: is_match('abc', 'a*c?') == False"""
    assert is_match("abc", "a*c?") is False

def test_is_match_complex_pattern_true_case_3():
    """Tests a complex case derived from doctests: is_match('baaabab','*****ba*****ba') == False (Re-checking based on provided known values)"""
    # Based on provided known values: is_match('baaabab','*****ba*****ba') -> False
    string = 'baaabab'
    pattern = '*****ba*****ba'
    assert is_match(string, pattern) is False

def test_is_match_complex_pattern_true_case_4():
    """Tests a complex case derived from doctests: is_match('baaabab','*****ba*****ab') == True"""
    string = 'baaabab'
    pattern = '*****ba*****ab'
    assert is_match(string, pattern) is True

def test_is_match_boundary_case_empty_string_pattern():
    """Tests matching an empty string against a non-empty pattern."""
    assert is_match("", "a") is False
    assert is_match("", "*") is True