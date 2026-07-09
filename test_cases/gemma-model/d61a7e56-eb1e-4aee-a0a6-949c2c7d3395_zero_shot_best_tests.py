import pytest
from source_module import find_min_rotate, find_min_rotate_recur

def test_find_min_rotate_standard_rotation():
    """Tests finding the minimum element in a standard rotated array."""
    # Example: 4 5 6 7 0 1 2. Minimum is 0.
    array = [4, 5, 6, 7, 0, 1, 2]
    assert find_min_rotate(array) == 0

def test_find_min_rotate_no_rotation():
    """Tests finding the minimum element in a sorted (non-rotated) array."""
    # Example: 1 2 3 4 5. Minimum is 1.
    array = [1, 2, 3, 4, 5]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_minimum_at_start():
    """Tests case where the minimum element is the first element."""
    # Example: 1 2 3 4. Minimum is 1.
    array = [1, 2, 3, 4]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_minimum_at_end():
    """Tests case where the minimum element is the last element (after rotation)."""
    # Example: 3 4 5 1. Minimum is 1.
    array = [3, 4, 5, 1]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_single_element():
    """Tests the edge case of an array with only one element."""
    array = [5]
    assert find_min_rotate(array) == 5

def test_find_min_rotate_two_elements_rotated():
    """Tests a two-element array rotated."""
    # Example: [2, 1]. Minimum is 1.
    array = [2, 1]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_two_elements_sorted():
    """Tests a two-element sorted array."""
    # Example: [1, 2]. Minimum is 1.
    array = [1, 2]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_array_with_duplicates_assumption_check():
    """
    Tests an array where the minimum is found via binary search logic.
    (Assuming no duplicates as per problem statement, but testing structure).
    Example: 6 7 1 2 3 4 5. Minimum is 1.
    """
    array = [6, 7, 1, 2, 3, 4, 5]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_large_array():
    """Tests a larger, more complex rotated array."""
    # Original sorted: 10 20 30 40 50 60 70 80
    # Rotated: 50 60 70 80 10 20 30 40. Minimum is 10.
    array = [50, 60, 70, 80, 10, 20, 30, 40]
    assert find_min_rotate(array) == 10

def test_find_min_rotate_array_with_pivot_near_middle():
    """Tests a case where the pivot point is near the middle."""
    # Original sorted: 1 2 3 4 5 6 7
    # Rotated: 5 6 7 1 2 3 4. Minimum is 1.
    array = [5, 6, 7, 1, 2, 3, 4]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_recur_standard_rotation():
    """Tests find_min_rotate_recur on a standard rotated array."""
    # Example: 4 5 6 7 0 1 2. Minimum is 0.
    array = [4, 5, 6, 7, 0, 1, 2]
    assert find_min_rotate_recur

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import find_min_rotate, find_min_rotate_recur

def test_find_min_rotate_edge_case_empty_array():
    """
    Test case for an empty array. Although the problem implies a non-empty array,
    we test robustness. The current implementation will likely raise an IndexError
    if array is empty, but we test the behavior based on the loop condition.
    """
    array = []
    # Based on the implementation, len(array) - 1 will be -1. low=0, high=-1. Loop condition low < high fails immediately.
    # It will try to return array[low] which is array[0] -> IndexError.
    with pytest.raises(IndexError):
        find_min_rotate(array)

def test_find_min_rotate_single_element():
    """
    Test case for a single-element array. This covers boundary conditions for length 1.
    """
    array = [5]
    assert find_min_rotate(array) == 5

def test_find_min_rotate_two_elements_rotated():
    """
    Test case for two elements rotated (e.g., [2, 1]). This tests the core logic
    where the minimum is at the end.
    """
    array = [2, 1]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_two_elements_sorted():
    """
    Test case for two elements that are already sorted (no rotation).
    This tests the path where array[mid] <= array[high] always holds.
    """
    array = [1, 2]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_minimum_at_start():
    """
    Test case where the minimum element is the first element (no rotation or full rotation).
    """
    array = [1, 2, 3, 4, 5]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_minimum_at_end():
    """
    Test case where the minimum element is the last element after rotation.
    Example: [4, 5, 1, 2, 3]. Minimum is 1.
    """
    array = [4, 5, 1, 2, 3]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_complex_rotation():
    """
    Test case for a complex rotation pattern to ensure the binary search logic
    correctly narrows down to the minimum element.
    Example: [6, 7, 1, 2, 3, 4, 5]. Minimum is 1.
    """
    array = [6, 7, 1, 2, 3, 4, 5]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_array_with_large_values():
    """
    Test case using larger numbers to ensure integer arithmetic for mid calculation
    and comparisons works correctly.
    Example: [10, 20, 30, 40, 5, 15]
    """
    array = [10, 20, 30, 40, 5, 15]
    assert find_min_rotate(array) == 5

def test_find_min_rotate_array_with_small_values():
    """
    Test case using small values to check boundary conditions near 0 and 1.
    Example: [3, 1, 2]
    """
    array = [3, 1, 2]
    assert find_min_rotate(array) == 1

def test_find_min_rotate_recur_no_rotation():
    """
    Test case for find_min_rotate_recur on a fully sorted array (no rotation).
    This tests the base case handling in the recursion.
    """
    array = [1, 2, 3, 4, 5]
    assert find_min_rotate_recur(array, 0, 4) == 1