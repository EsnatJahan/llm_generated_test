import pytest
from source_module import reverse, reverse_words

def test_reverse_basic_case():
    """Test the reverse function with a simple list."""
    arr = [1, 2, 3, 4, 5]
    i, j = 0, 4
    expected_array = [5, 4, 3, 2, 1]
    reverse(arr, i, j)
    assert arr == expected_array

def test_reverse_empty_array():
    """Test the reverse function with an empty list."""
    arr = []
    i, j = 0, -1  # i < j condition (0 < -1) is immediately false
    reverse(arr, i, j)
    assert arr == []

def test_reverse_single_element_array():
    """Test the reverse function with an array containing a single element."""
    arr = [42]
    i, j = 0, 0  # i < j condition (0 < 0) is immediately false
    reverse(arr, i, j)
    assert arr == [42]

def test_reverse_array_with_even_length():
    """Test the reverse function with an array of even length."""
    arr = [10, 20, 30, 40]
    i, j = 0, 3
    expected_array = [40, 30, 20, 10]
    reverse(arr, i, j)
    assert arr == expected_array

def test_reverse_array_with_odd_length():
    """Test the reverse function with an array of odd length."""
    arr = ['a', 'b', 'c', 'd', 'e']
    i, j = 0, 4
    expected_array = ['e', 'd', 'c', 'b', 'a']
    reverse(arr, i, j)
    assert arr == expected_array

def test_reverse_with_overlapping_indices():
    """Test the reverse function where indices might cross or meet."""
    arr = [1, 2, 3, 4]
    i, j = 1, 2
    expected_array = [1, 3, 2, 4]
    reverse(arr, i, j)
    assert arr == expected_array

def test_reverse_words_normal_case():
    """Test reverse_words with a standard string containing multiple words."""
    input_string = "hello world this is a test"
    expected_output = "test a is this world hello"
    actual_output = reverse_words(input_string)
    assert actual_output == expected_output

def test_reverse_words_leading_trailing_spaces():
    """Test reverse_words handling leading and trailing whitespace."""
    input_string = "  leading and trailing  "
    expected_output = "trailing and leading"
    actual_output = reverse_words(input_string)
    assert actual_output == expected_output

def test_reverse_words_multiple_internal_spaces():
    """Test reverse_words handling multiple spaces between words."""
    input_string = "word1   word2    word3"
    expected_output = "word3 word2 word1"
    actual_output = reverse_words(input_string)
    assert actual_output == expected_output

def test_reverse_words_empty_string():
    """Test reverse_words with an empty string."""
    input_string = ""
    expected_output = ""
    actual_output = reverse_words(input_string)
    assert actual_output == expected_output

def test_reverse_words_string_with_only_spaces():
    """Test reverse_words with a string containing only spaces."""
    input_string = "   \t  "
    expected_output = ""
    actual_output = reverse_words(input_string)
    assert actual_output == expected_output

def test_reverse_words_single_word():
    """Test reverse_words with a single word."""
    input_string = "single"
    expected_output = "single"
    actual_output = reverse_words(input_string)
    assert actual_output == expected_output