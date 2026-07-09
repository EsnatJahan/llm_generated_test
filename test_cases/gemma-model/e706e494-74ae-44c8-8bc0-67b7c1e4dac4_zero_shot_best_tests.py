import pytest
from source_module import word_pattern

def test_word_pattern_example_1_true():
    """Test case based on Example 1: pattern = "abba", str = "dog cat cat dog" should return True."""
    pattern = "abba"
    str_input = "dog cat cat dog"
    assert word_pattern(pattern, str_input) is True

def test_word_pattern_example_2_false():
    """Test case based on Example 2: pattern = "abba", str = "dog cat cat fish" should return False."""
    pattern = "abba"
    str_input = "dog cat cat fish"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_example_3_false_duplicate_mapping():
    """Test case based on Example 3: pattern = "aaaa", str = "dog cat cat dog" should return False (due to 'a' mapping to two different words)."""
    pattern = "aaaa"
    str_input = "dog cat cat dog"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_example_4_false_duplicate_word_mapping():
    """Test case based on Example 4: pattern = "abba", str = "dog dog dog dog" should return False (due to 'a' mapping to 'dog' twice)."""
    pattern = "abba"
    str_input = "dog dog dog dog"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_simple_true_case():
    """Test a simple case where a bijection exists."""
    pattern = "ab"
    str_input = "dog cat"
    assert word_pattern(pattern, str_input) is True

def test_word_pattern_simple_false_length_mismatch():
    """Test case where the length of pattern and words in str do not match."""
    pattern = "ab"
    str_input = "dog cat cat"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_pattern_longer_than_str_words():
    """Test case where pattern length is greater than the number of words in str."""
    pattern = "abc"
    str_input = "dog cat"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_pattern_shorter_than_str_words():
    """Test case where pattern length is shorter than the number of words in str."""
    pattern = "ab"
    str_input = "dog cat cat"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_pattern_with_repeated_letters_valid():
    """Test a case with repeated letters in the pattern that is valid."""
    pattern = "aba"
    str_input = "dog cat dog"
    # a -> dog, b -> cat, a -> dog (Valid if the mapping is consistent)
    assert word_pattern(pattern, str_input) is True

def test_word_pattern_pattern_with_repeated_letters_invalid():
    """Test a case with repeated letters in the pattern that is invalid (violates bijection)."""
    pattern = "aba"
    str_input = "dog cat cat"
    # a -> dog, b -> cat, a -> cat (Invalid because 'a' maps to 'dog' then 'cat')
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_empty_string_input():
    """Test case with an empty string input for str."""
    pattern = "a"
    str_input = ""
    # str.split() on "" results in [], length 0 != length 1, so should be False
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_empty_pattern():
    """Test case with an empty pattern."""
    pattern = ""
    str_input = "dog cat"
    # len("") is 0. list_str = ["dog", "cat"], len(list_str) is 2. 2 != 0, so should be False
    assert word_pattern(pattern, str_input) is False