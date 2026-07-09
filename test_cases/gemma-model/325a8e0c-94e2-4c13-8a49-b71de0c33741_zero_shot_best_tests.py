import pytest
from source_module import find_unique_number

def test_find_unique_number_standard_case_1():
    """Tests a standard case where the unique number is at the end."""
    arr = [1, 1, 2, 2, 3]
    expected = 3
    assert find_unique_number(arr) == expected

def test_find_unique_number_standard_case_2():
    """Tests another standard case with different numbers."""
    arr = [4, 5, 4, 6, 6]
    expected = 5
    assert find_unique_number(arr) == expected

def test_find_unique_number_single_element():
    """Tests the edge case where the list contains only one element."""
    arr = [7]
    expected = 7
    assert find_unique_number(arr) == expected

def test_find_unique_number_duplicate_at_start():
    """Tests a case where duplicates appear at the beginning."""
    arr = [10, 20, 10]
    expected = 20
    assert find_unique_number(arr) == expected

def test_find_unique_number_empty_list_raises_value_error():
    """Tests that an empty list raises a ValueError."""
    arr = []
    with pytest.raises(ValueError) as excinfo:
        find_unique_number(arr)
    assert "input list must not be empty" in str(excinfo.value)

def test_find_unique_number_list_with_mixed_types_raises_type_error():
    """Tests that a list containing non-integers raises a TypeError."""
    arr = [1, 'a', 1]
    with pytest.raises(TypeError) as excinfo:
        find_unique_number(arr)
    assert "all elements must be integers" in str(excinfo.value)

def test_find_unique_number_all_duplicates_except_one():
    """Tests a case with larger numbers to ensure XOR logic holds."""
    arr = [100, 100, 50, 50, 99]
    # 100 ^ 100 ^ 50 ^ 50 ^ 99 = 99
    expected = 99
    assert find_unique_number(arr) == expected

def test_find_unique_number_large_numbers():
    """Tests with larger integer values."""
    arr = [1000, 2000, 1000, 5000, 2000]
    # 1000 ^ 1000 ^ 2000 ^ 2000 ^ 5000 = 5000
    expected = 5000
    assert find_unique_number(arr) == expected