import pytest
from source_module import find_min_rotate, find_min_rotate_recur

def test_find_min_rotate_standard_rotation():
    """Tests finding the minimum element in a standard rotated array."""
    # Example: 4 5 6 7 0 1 2. Minimum is 0.
    array1 = [4, 5, 6, 7, 0, 1, 2]
    assert find_min_rotate(array1) == 0

def test_find_min_rotate_no_rotation():
    """Tests finding the minimum element when the array is not rotated (fully sorted)."""
    # Example: 1 2 3 4 5. Minimum is 1.
    array2 = [1, 2, 3, 4, 5]
    assert find_min_rotate(array2) == 1

def test_find_min_rotate_minimum_at_start():
    """Tests case where the minimum element is the first element."""
    # Example: 1 2 3 4. Minimum is 1.
    array3 = [1, 2, 3, 4]
    assert find_min_rotate(array3) == 1

def test_find_min_rotate_minimum_at_end():
    """Tests case where the minimum element is the last element (due to rotation)."""
    # Example: 3 4 5 1. Minimum is 1.
    array4 = [3, 4, 5, 1]
    assert find_min_rotate(array4) == 1

def test_find_min_rotate_single_element():
    """Tests the edge case of an array with only one element."""
    array5 = [5]
    assert find_min_rotate(array5) == 5

def test_find_min_rotate_two_elements_rotated():
    """Tests a two-element array rotated."""
    # Example: [2, 1]. Minimum is 1.
    array6 = [2, 1]
    assert find_min_rotate(array6) == 1

def test_find_min_rotate_two_elements_sorted():
    """Tests a two-element array that is already sorted."""
    # Example: [1, 2]. Minimum is 1.
    array7 = [1, 2]
    assert find_min_rotate(array7) == 1

def test_find_min_rotate_large_array():
    """Tests a larger, more complex rotated array."""
    # Array: 6, 7, 8, 1, 2, 3, 4, 5. Minimum is 1.
    array8 = [6, 7, 8, 1, 2, 3, 4, 5]
    assert find_min_rotate(array8) == 1

def test_find_min_rotate_array_with_many_duplicates_if_allowed_by_assumption():
    """
    Tests an array where the minimum is unique, adhering to the 'no duplicate exists' assumption.
    If duplicates were allowed, the logic might need adjustment, but we test based on the contract.
    """
    # Array: 5, 5, 1, 2, 3. (Assuming the problem statement implies unique elements, 
    # this test uses unique elements for strict adherence to the prompt's assumption).
    array9 = [5, 1, 2, 3, 4]
    assert find_min_rotate(array9) == 1

def test_find_min_rotate_recur_standard_rotation():
    """Tests find_min_rotate_recur on a standard rotated array."""
    # Array: 4 5 6 7 0 1 2. Minimum is 0.
    array10 = [4, 5, 6, 7, 0, 1, 2]
    assert find_min_rotate_recur(array10, 0, 6) == 0

def test_find_min_rotate_recur_minimum_at_start():
    """Tests find_min_rotate_recur when the minimum is at the start."""
    # Array: 1 2 3 4. Minimum is 1.
    array11 = [1, 2, 3, 4]