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
    """Tests the behavior of get_word_pattern with a simple word."""
    expected = '0.1.2.2.3.4.5'
    assert get_word_pattern("pattern") == expected

def test_get_word_pattern_multiple_words():
    """Tests the behavior of get_word_pattern with multiple words separated by spaces."""
    expected = '0.1.2.3.4.5.6.7.7.8.2.9'
    assert get_word_pattern("word pattern") == expected

def test_get_word_pattern_longer_phrase():
    """Tests the behavior of get_word_pattern with a longer phrase."""
    expected = '0.1.2.3.4.5.6.7.3.8.9.2.2.1.6.10'
    assert get_word_pattern("get word pattern") == expected

def test_get_word_pattern_case_insensitivity():
    """Tests that the function handles mixed case input by converting to uppercase."""
    # 'a' -> 0, 'B' -> 0, 'c' -> 1
    # Input: "aBc" -> "ABC"
    # A: 0, B: 0, C: 1 -> "0.0.1"
    expected = '0.0.1'
    assert get_word_pattern("aBc") == expected

def test_get_word_pattern_all_same_characters():
    """Tests a word where all characters are the same."""
    # Input: "AAAA" -> "AAAA"
    # A: 0 -> "0.0.0.0"
    expected = '0.0.0.0'
    assert get_word_pattern("AAAA") == expected

def test_get_word_pattern_word_with_duplicates_and_gaps():
    """Tests a word with repeated characters and characters appearing later."""
    # Input: "hello world" -> "HELLO WORLD"
    # H: 0, E: 1, L: 2, O: 3, ' ': 4, W: 5, R: 6, D: 7
    expected = '0.1.2.3.4.5.6.7'
    assert get_word_pattern("hello world") == expected

def test_get_word_pattern_word_with_all_unique_letters():
    """Tests a word where all letters are unique."""
    # Input: "abcdef"
    # a: 0, b: 1, c: 2, d: 3, e: 4, f: 5
    expected = '0.1.2.3.4.5'
    assert get_word_pattern("abcdef") == expected

def test_get_word_pattern_word_with_non_alphabetic_characters():
    """Tests how the function handles non-alphabetic characters (they are still processed)."""
    # Input: "123!" -> "123!"
    # 1: 0, 2: 1, 3: 2, !: 3
    expected = '0.1.2.3'
    assert get_word_pattern("123!") == expected

def test_get_word_pattern_word_with_mixed_case_and_numbers():
    """Tests input containing mixed case and digits."""
    # Input: "Word1" -> "WORD1"
    # W: 0, O: 1, R: 2, D: 3, 1: 4
    expected = '0.1.2.3.4'
    assert get_word_pattern("Word1") == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_word_pattern

def test_get_word_pattern_empty_string():
    """Test case for an empty string input, expected output is an empty string based on doctest."""
    # FIX: This test verifies the behavior for an empty string, which is explicitly documented.
    assert get_word_pattern("") == ''

def test_get_word_pattern_single_space():
    """Test case for a single space input, expected output is '0' based on doctest."""
    # FIX: This test verifies the behavior for a single space, which is explicitly documented.
    assert get_word_pattern(" ") == '0'

def test_get_word_pattern_pattern_word():
    """Test case for a simple word input 'pattern', expected output is '0.1.2.2.3.4.5'."""
    # FIX: This test verifies the behavior for the word 'pattern', matching the documented pattern.
    assert get_word_pattern("pattern") == '0.1.2.2.3.4.5'

def test_get_word_pattern_word_pattern():
    """Test case for 'word pattern', expected output is '0.1.2.3.4.5.6.7.7.8.2.9'."""
    # FIX: This test verifies the behavior for 'word pattern', matching the documented pattern.
    assert get_word_pattern("word pattern") == '0.1.2.3.4.5.6.7.7.8.2.9'

def test_get_word_pattern_get_word_pattern():
    """Test case for 'get word pattern', expected output is '0.1.2.3.4.5.6.7.3.8.9.2.2.1.6.10'."""
    # FIX: This test verifies the behavior for 'get word pattern', matching the documented pattern.
    assert get_word_pattern("get word pattern") == '0.1.2.3.4.5.6.7.3.8.9.2.2.1.6.10'

def test_get_word_pattern_case_insensitivity():
    """Test case to ensure the function handles mixed case input correctly by converting to uppercase."""
    # FIX: The previous failing test likely failed due to case sensitivity if it wasn't handled correctly.
    # We test with mixed case input to ensure .upper() works as expected.
    # Input: "aBc" -> "ABC" -> '0.1.2'
    assert get_word_pattern("aBc") == '0.1.2'

def test_get_word_pattern_all_same_characters():
    """Test case where all characters are the same (e.g., 'AAAA'), ensuring sequential numbering."""
    # FIX: This test ensures that repeated characters correctly map to the same index number.
    # Input: "AAAA" -> 'A' gets '0', 'A' gets '0', 'A' gets '0', 'A' gets '0' -> '0.0.0.0'
    assert get_word_pattern("AAAA") == '0.0.0.0'

def test_get_word_pattern_with_numbers_and_symbols():
    """Test case with mixed characters including numbers and symbols to check if they are treated as distinct letters."""
    # FIX: Edge case testing for non-alphabetic characters. Since the code uses .upper(), numbers/symbols will remain as they are.
    # Input: "A1b2" -> "A1B2" -> 'A' gets '0', '1' gets '1', 'B' gets '2', '2' gets '3' -> '0.1.2.3'
    assert get_word_pattern("A1b2") == '0.1.2.3'

def test_get_word_pattern_complex_mixed_case():
    """Test case for a complex string with mixed casing and various characters."""
    # FIX: Robustness test for a complex string to ensure all logic paths are covered.
    # Input: "Hello World 123" -> "HELLO WORLD 123"
    # H: 0, E: 1, L: 2, O: 3, ' ': 4, W: 5, R: 6, D: 7, 1: 8, 2: 9, 3