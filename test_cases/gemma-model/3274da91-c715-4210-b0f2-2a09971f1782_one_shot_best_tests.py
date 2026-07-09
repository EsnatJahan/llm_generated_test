import pytest
from source_module import get_word_pattern

def test_get_word_pattern_empty_string():
    """Tests the behavior of get_word_pattern with an empty string."""
    expected = ''
    assert get_word_pattern("") == expected

def test_get_word_pattern_single_space():
    """Tests the behavior of get_word_pattern with a single space."""
    expected = '0'
    assert get_word_pattern(" ") == expected

def test_get_word_pattern_simple_word():
    """Tests the pattern generation for a simple word like 'pattern'."""
    expected = '0.1.2.2.3.4.5'
    assert get_word_pattern("pattern") == expected

def test_get_word_pattern_two_words():
    """Tests the pattern generation for a word with a space, like 'word pattern'."""
    expected = '0.1.2.3.4.5.6.7.7.8.2.9'
    assert get_word_pattern("word pattern") == expected

def test_get_word_pattern_longer_phrase():
    """Tests the pattern generation for a longer phrase like 'get word pattern'."""
    expected = '0.1.2.3.4.5.6.7.3.8.9.2.2.1.6.10'
    assert get_word_pattern("get word pattern") == expected

def test_get_word_pattern_all_uppercase():
    """Tests that the function correctly handles uppercase input by converting it to uppercase."""
    # 'A' -> 0, 'B' -> 1, 'A' -> 0
    expected = '0.1.0'
    assert get_word_pattern("aBa") == expected
    assert get_word_pattern("ABC") == '0.1.2'

def test_get_word_pattern_mixed_case():
    """Tests that the function correctly handles mixed-case input by converting it to uppercase."""
    # 'aBc' -> 'ABC' -> '0.1.2'
    expected = '0.1.2'
    assert get_word_pattern("aBc") == expected

def test_get_word_pattern_repeated_characters():
    """Tests the pattern generation when characters are repeated consecutively."""
    # 'aa' -> 'A' (0), 'A' (0) -> '0.0'
    expected = '0.0'
    assert get_word_pattern("aa") == expected
    assert get_word_pattern("bbb") == '0.1.2'

def test_get_word_pattern_with_numbers_as_letters():
    """Tests behavior when the input contains characters that are not standard letters (e.g., numbers)."""
    # '123' -> '123' -> '0.1.2'
    expected = '0.1.2'
    assert get_word_pattern("123") == expected

def test_get_word_pattern_with_symbols():
    """Tests behavior when the input contains symbols."""
    # '!@#' -> '!@#' -> '0.1.2'
    expected = '0.1.2'
    assert get_word_pattern("!@#") == expected

def test_get_word_pattern_complex_sequence():
    """Tests a sequence that tests the incrementing logic across multiple words."""
    # 'a b c' -> 'A B C' -> 0.1.2
    expected = '0.1.2'
    assert get_word_pattern("a b c") == expected