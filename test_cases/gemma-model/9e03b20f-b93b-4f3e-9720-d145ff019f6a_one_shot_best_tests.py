import pytest
from source_module import rotate_array

def test_rotate_array_positive_steps_normal_case():
    """Tests rotation to the right with a positive step that is less than the length."""
    arr = [1, 2, 3, 4, 5]
    expected = [4, 5, 1, 2, 3]
    assert rotate_array(arr, 2) == expected

def test_rotate_array_negative_steps_left_rotation():
    """Tests rotation to the left using a negative step."""
    arr = [1, 2, 3, 4, 5]
    expected = [3, 4, 5, 1, 2]
    assert rotate_array(arr, -2) == expected

def test_rotate_array_large_positive_steps():
    """Tests rotation where steps are larger than the array length (should wrap around)."""
    arr = [1, 2, 3, 4, 5]
    # 7 % 5 = 2 steps right rotation
    expected = [4, 5, 1, 2, 3]
    assert rotate_array(arr, 7) == expected

def test_rotate_array_steps_equal_to_length():
    """Tests rotation where steps equal the length of the array (should result in the original array)."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert rotate_array(arr, 5) == expected

def test_rotate_array_empty_list():
    """Tests rotation on an empty list, which should return an empty list."""
    arr = []
    expected = []
    assert rotate_array(arr, 3) == expected

def test_rotate_array_single_element_list():
    """Tests rotation on a list with only one element."""
    arr = [42]
    expected = [42]
    assert rotate_array(arr, 10) == expected

def test_rotate_array_steps_greater_than_length():
    """Tests rotation with a very large step count."""
    arr = [10, 20, 30]
    # 7 % 3 = 1 step right rotation: [30, 10, 20]
    expected = [30, 10, 20]
    assert rotate_array(arr, 7) == expected

def test_rotate_array_with_negative_steps_and_large_length():
    """Tests rotation with negative steps and a longer array."""
    arr = [1, 2, 3, 4, 5, 6]
    # -2 steps left rotation is equivalent to 4 steps right rotation (6 - 2 = 4)
    # [1, 2, 3, 4, 5, 6] -> [5, 6, 1, 2, 3, 4] (Wait, checking logic: -2 means left rotation)
    # Expected for -2: [3, 4, 5, 6, 1, 2] (1 and 2 move to the end)
    expected = [3, 4, 5, 6, 1, 2]
    assert rotate_array(arr, -2) == expected

def test_rotate_array_with_negative_steps_and_large_magnitude():
    """Tests rotation with a large negative step."""
    arr = [1, 2, 3, 4, 5]
    # -7 steps left rotation. 5 % 5 = 0. Equivalent to 0 rotation.
    expected = [1, 2, 3, 4, 5]
    assert rotate_array(arr, -7) == expected

def test_rotate_array_list_with_duplicates():
    """Tests rotation on a list containing duplicate elements."""
    arr = [1, 2, 1, 3]
    # Rotate by 1 step right: [3, 1, 2, 1]
    expected = [3, 1, 2, 1]
    assert rotate_array(arr, 1) == expected

def test_rotate_array_with_negative_and_large_steps():
    """Tests rotation with a large negative step that results in a specific rotation."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import rotate_array

def test_rotate_array_example_positive_steps():
    """
    Test case derived from doctest: rotate_array([1, 2, 3, 4, 5], 2) should yield [4, 5, 1, 2, 3].
    This covers the main logic path for positive rotation steps.
    """
    arr = [1, 2, 3, 4, 5]
    steps = 2
    expected = [4, 5, 1, 2, 3]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_example_negative_steps_left_rotation():
    """
    Test case derived from doctest: rotate_array([1, 2, 3, 4, 5], -2) should yield [3, 4, 5, 1, 2].
    This specifically tests the handling of negative steps, which should be converted to a positive equivalent rotation.
    """
    arr = [1, 2, 3, 4, 5]
    steps = -2
    expected = [3, 4, 5, 1, 2]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_large_positive_steps():
    """
    Test case derived from doctest: rotate_array([1, 2, 3, 4, 5], 7) should yield [4, 5, 1, 2, 3].
    This tests the modulo operation (steps % n) to handle steps larger than the array length.
    """
    arr = [1, 2, 3, 4, 5]
    steps = 7
    expected = [4, 5, 1, 2, 3]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_empty_list():
    """
    Test case derived from doctest: rotate_array([], 3) should yield [].
    This tests the base case where the input array is empty.
    """
    arr = []
    steps = 3
    expected = []
    assert rotate_array(arr, steps) == expected

def test_rotate_array_single_element_list():
    """
    Test case for an edge case: rotating a list with only one element.
    n=1. steps % 1 = 0. Rotation should result in the original list.
    """
    arr = [42]
    steps = 5
    expected = [42]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_steps_equal_to_length():
    """
    Test case for an edge case: steps equal to the length of the array.
    This should result in no effective rotation (steps % n = 0).
    """
    arr = [1, 2, 3]
    steps = 3
    expected = [1, 2, 3]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_steps_zero():
    """
    Test case for an edge case: steps is zero.
    This should result in the original list.
    """
    arr = [1, 2, 3, 4]
    steps = 0
    expected = [1, 2, 3, 4]
    assert rotate_array(arr, steps) == expected

def test_rotate_array_with_negative_steps_large_magnitude():
    """
    Test case to ensure negative steps are correctly normalized using the modulo arithmetic
    (steps += n) before the reversal logic is applied.
    """
    arr = [1, 2, 3, 4, 5]
    steps = -7  # Equivalent to -7 % 5 = -2. Then -2 + 5 = 3. Rotation by 3 steps right.
    # Rotation by 3 steps right: [3, 4, 5, 1, 2]
    expected = [3, 4, 5, 1, 2]
    assert rotate_array(arr, steps) == expected