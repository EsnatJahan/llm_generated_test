import pytest
from source_module import bitap_string_match

def test_bitap_match_found_in_middle():
    """Tests a standard case where the pattern is found in the middle of the text."""
    text = 'abdabababc'
    pattern = 'ababc'
    expected = 5
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_single_character():
    """Tests finding a single character pattern."""
    text = 'aaaaaaaaaaaaaaaaaa'
    pattern = 'a'
    expected = 0
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_full_text_match():
    """Tests when the pattern is the entire text."""
    text = 'zxywsijdfosdfnso'
    pattern = 'zxywsijdfosdfnso'
    expected = 0
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_empty_pattern():
    """Tests the edge case where the pattern is an empty string, which should return 0."""
    text = 'abdabababc'
    pattern = ''
    expected = 0
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_at_end():
    """Tests finding the pattern at the very end of the text."""
    text = 'abcxyzpattern'
    pattern = 'pattern'
    expected = 6
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_at_start():
    """Tests finding the pattern at the very beginning of the text."""
    text = 'patternabcxyz'
    pattern = 'pattern'
    expected = 0
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_single_char_occurrence():
    """Tests finding a single character pattern that appears later in the text."""
    text = 'abdabababc'
    pattern = 'c'
    expected = 9
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_not_found():
    """Tests a case where the pattern does not exist in the text."""
    text = 'abcdefgh'
    pattern = 'xyz'
    expected = -1
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_longer_than_text():
    """Tests the boundary condition where the pattern is longer than the text."""
    text = 'short'
    pattern = 'toolongpattern'
    expected = -1
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_longer_than_text_but_found_in_doctest_example():
    """
    Tests the specific case derived from the doctest:
    bitap_string_match('abdabababc', 'fofosdfo') should equal bitap_string_match('abdab', 'fofosdfo')
    This implies that if the pattern is longer than the text, the result should be -1,
    unless the doctest implies a specific behavior for pattern length vs text length.
    Given the implementation checks `if m > len(text): return -1`, we test for -1.
    """
    text = 'abdabababc'
    pattern = 'fofosdfo'
    expected = -1
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_with_repeated_chars():
    """Tests a case with repeated characters in both text and pattern."""
    text = 'abababa'
    pattern = 'aba'
    # 'aba' starts at index 0
    expected = 0
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_with_different_chars():
    """Tests a case with distinct characters."""
    text = 'abcdefgh'
    pattern = 'cde'
    expected = 2
    assert bitap_string_match(text, pattern) == expected

def test_bitap_match_pattern_not_found_complex():
    """Tests a complex case where the pattern is not found."""
    text = 'abcdefgh'