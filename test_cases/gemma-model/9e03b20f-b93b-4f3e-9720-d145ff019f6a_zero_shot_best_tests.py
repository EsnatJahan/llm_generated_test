import pytest
from source_module import rotate_array

def test_rotate_array_positive_steps():
    """Tests rotation to the right with a positive step value."""
    arr = [1, 2, 3, 4, 5]
    steps = 2
    expected = [4, 5, 1, 2, 3]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_negative_steps_left_rotation():
    """Tests rotation to the left using a negative step value."""
    arr = [1, 2, 3, 4, 5]
    steps = -2
    expected = [3, 4, 5, 1, 2]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_steps_greater_than_length():
    """Tests rotation where steps are larger than the array length."""
    arr = [1, 2, 3, 4, 5]
    steps = 7  # 7 % 5 = 2, equivalent to rotating by 2
    expected = [4, 5, 1, 2, 3]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_empty_list():
    """Tests rotation on an empty list."""
    arr = []
    steps = 3
    expected = []
    assert rotate_array(arr, steps) == expected

def test_rotate_array_no_rotation():
    """Tests rotation with steps equal to the length of the array."""
    arr = [1, 2, 3]
    steps = 3
    expected = [1, 2, 3]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_single_element():
    """Tests rotation on a list with only one element."""
    arr = [42]
    steps = 5
    expected = [42]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_rotation_by_one():
    """Tests rotation by exactly one position to the right."""
    arr = [1, 2, 3]
    steps = 1
    expected = [3, 1, 2]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_rotation_by_n_minus_one():
    """Tests rotation by n-1 positions (equivalent to one position left)."""
    arr = [1, 2, 3]
    steps = 2
    expected = [2, 3, 1]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_with_negative_and_large_steps():
    """Tests a combination of negative and large steps."""
    arr = [10, 20, 30, 40]
    steps = -6  # -6 % 4 = -2. Then -2 + 4 = 2. Rotate right by 2.
    expected = [30, 40, 10, 20]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_with_duplicates():
    """Tests rotation on a list containing duplicate elements."""
    arr = [1, 2, 1, 3]
    steps = 3  # 3 % 4 = 3. Rotate right by 3.
    expected = [2, 1, 3, 1]
    assert rotate_array(arr, steps) == expected