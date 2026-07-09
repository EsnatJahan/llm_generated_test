import pytest
from source_module import find_unique_number

def test_find_unique_number_standard_case_one():
    """Tests the function with a standard list where the unique number is 3."""
    assert find_unique_number([1, 1, 2, 2, 3]) == 3

def test_find_unique_number_standard_case_five():
    """Tests the function with a standard list where the unique number is 5."""
    assert find_unique_number([4, 5, 4, 6, 6]) == 5

def test_find_unique_number_single_element():
    """Tests the function with a list containing only one element."""
    assert find_unique_number([7]) == 7

def test_find_unique_number_multiple_elements():
    """Tests the function with a list containing multiple elements."""
    assert find_unique_number([10, 20, 10]) == 20

def test_find_unique_number_empty_list_raises_value_error():
    """Tests that an empty list raises a ValueError."""
    with pytest.raises(ValueError, match="input list must not be empty"):
        find_unique_number([])

def test_find_unique_number_list_with_non_integers_raises_type_error():
    """Tests that a list containing non-integers raises a TypeError."""
    with pytest.raises(TypeError, match="all elements must be integers"):
        find_unique_number([1, 'a', 1])

def test_find_unique_number_list_with_floats_raises_type_error():
    """Tests that a list containing floats raises a TypeError."""
    with pytest.raises(TypeError, match="all elements must be integers"):
        find_unique_number([1.0, 1.0, 2.0])