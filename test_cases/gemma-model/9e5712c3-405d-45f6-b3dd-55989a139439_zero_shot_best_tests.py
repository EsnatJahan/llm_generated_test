from __future__ import annotations
import pytest
from source_module import is_square_free

def test_is_square_free_from_doctests_false():
    """Tests the doctest case where repetition exists, expecting False."""
    assert is_square_free([1, 1, 2, 3, 4]) is False

def test_is_square_free_from_doctests_true_mixed_types():
    """Tests the doctest case with mixed types (int, str, float), expecting True."""
    # Based on doctest: is_square_free([1, 3, 4, 'sd', 0.0]) -> True
    assert is_square_free([1, 3, 4, 'sd', 0.0]) is True

def test_is_square_free_from_doctests_true_float_zero():
    """Tests the doctest case with floats including zero, expecting True."""
    # Based on doctest: is_square_free([1, 0.5, 2, 0.0]) -> True
    assert is_square_free([1, 0.5, 2, 0.0]) is True

def test_is_square_free_from_doctests_false_repetition():
    """Tests the doctest case where repetition exists, expecting False."""
    # Based on doctest: is_square_free([1, 2, 2, 5]) -> False
    assert is_square_free([1, 2, 2, 5]) is False

def test_is_square_free_from_doctests_string_input():
    """Tests the doctest case where a string is passed, expecting True."""
    # Based on doctest: is_square_free('asd') -> True
    assert is_square_free('asd') is True

def test_is_square_free_type_handling_int_input():
    """Tests behavior when an integer is passed, expecting TypeError as per doctest trace."""
    # The doctest shows TypeError: 'int' object is not iterable for is_square_free(24).
    # Since the function implementation is len(set(factors)) == len(factors), 
    # passing an int will raise a TypeError because ints are not iterable.
    with pytest.raises(TypeError):
        is_square_free(24)

def test_is_square_free_empty_list():
    """Tests the edge case of an empty list."""
    # set([]) is empty (len=0), list([]) is empty (len=0). 0 == 0 is True.
    assert is_square_free([]) is True

def test_is_square_free_list_with_duplicates_only():
    """Tests a list where all elements are unique (should return True)."""
    assert is_square_free([1, 2, 3, 4]) is True

def test_is_square_free_list_with_all_duplicates():
    """Tests a list where all elements are identical (should return False if length > 1)."""
    assert is_square_free([5, 5, 5, 5]) is False

def test_is_square_free_list_with_one_duplicate():
    """Tests a list with one pair of duplicates (should return False)."""
    assert is_square_free([1, 2, 2, 5]) is False

def test_is_square_free_list_with_one_duplicate_and_one_one():
    """Tests a list with one duplicate and the number 1 (should return False)."""
    assert is_square_free([1, 1, 2, 3]) is False

def test_is_square_free_list_with_mixed_types_unique():
    """Tests a list of mixed types where all elements are unique (should return True)."""
    assert is_square_free(['a', 1, 3.14]) is True

def test_is_square_free_list_with_mixed_types_duplicates():
    """Tests a list of mixed types where duplicates exist (should return False)."""
    assert is_square_free(['a', 1, 'a', 3.14]) is False