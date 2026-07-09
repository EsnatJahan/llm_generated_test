import pytest
from source_module import word_pattern

def test_word_pattern_example_1_true():
    """Test case matching Example 1 where a bijection exists."""
    pattern = "abba"
    str_input = "dog cat cat dog"
    assert word_pattern(pattern, str_input) is True

def test_word_pattern_example_2_false():
    """Test case matching Example 2 where no bijection exists."""
    pattern = "abba"
    str_input = "dog cat cat fish"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_example_3_false_repeated_char():
    """Test case matching Example 3 where pattern requires unique mapping but input violates it."""
    pattern = "aaaa"
    str_input = "dog cat cat dog"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_example_4_false_repeated_char_different_mapping():
    """Test case matching Example 4 where pattern requires unique mapping but input violates it."""
    pattern = "abba"
    str_input = "dog dog dog dog"
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_simple_match():
    """Test a simple case with a direct bijection."""
    pattern = "ab"
    str_input = "apple banana"
    assert word_pattern(pattern, str_input) is True

def test_word_pattern_empty_pattern_and_string():
    """Test case with an empty pattern (should fail based on length check)."""
    pattern = ""
    str_input = "a b"
    # len(list_str) (2) != len(pattern) (0) -> returns False
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_pattern_longer_than_string():
    """Test case where pattern length exceeds string length."""
    pattern = "abc"
    str_input = "a b"
    # len(list_str) (2) != len(pattern) (3) -> returns False
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_pattern_shorter_than_string():
    """Test case where string length exceeds pattern length (should fail based on length check)."""
    pattern = "ab"
    str_input = "a b c"
    # len(list_str) (3) != len(pattern) (2) -> returns False
    assert word_pattern(pattern, str_input) is False

def test_word_pattern_pattern_with_repeated_chars_valid():
    """Test a case where pattern has repeated characters but mapping is still valid."""
    pattern = "aba"
    str_input = "dog cat dog"
    # a -> dog, b -> cat, a -> dog (This fails because 'a' must map consistently)
    # Let's re-evaluate the logic:
    # i=0: pattern[0]='a', list_str[0]='dog'. dict={'a':'dog'}, set_value={'dog'}
    # i=1: pattern[1]='b', list_str[1]='cat'. dict={'a':'dog', 'b':'cat'}, set_value={'dog', 'cat'}
    # i=2: pattern[2]='a', list_str[2]='dog'. dict['a']=='dog'. Returns True.
    assert word_pattern(pattern, str_input) is True

def test_word_pattern_pattern_with_repeated_chars_invalid():
    """Test a case where pattern has repeated characters but mapping is inconsistent."""
    pattern = "aba"
    str_input = "dog cat fish"
    # i=0: pattern[0]='a', list_str[0]='dog'. dict={'a':'dog'}, set_value={'dog'}
    # i=1: pattern[1]='b', list_str[1]='cat'. dict={'a':'dog', 'b':'cat'}, set_value={'dog', 'cat'}
    # i=2: pattern[2]='a', list_str[2]='fish'. dict['a'] ('dog') != 'fish'. Returns False.
    assert word_pattern(pattern, str_input) is False