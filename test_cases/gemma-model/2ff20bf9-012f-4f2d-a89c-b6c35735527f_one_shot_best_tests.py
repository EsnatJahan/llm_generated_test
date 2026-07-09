import pytest
from source_module import partition, kth_largest_element

def test_partition_integer_list_standard_case():
    """Tests partition with a list of integers based on doctest example."""
    arr = [3, 1, 4, 5, 9, 2, 6, 5, 3, 5]
    low = 0
    high = 9
    expected_pivot_index = 4
    result = partition(arr, low, high)
    assert result == expected_pivot_index
    # Check if the array is partitioned correctly (optional but good for partition testing)
    # After partition, arr[4] should be the pivot (which was 5, the last element)
    assert arr[result] == 5

def test_partition_integer_list_second_case():
    """Tests partition with another integer list example."""
    arr = [7, 1, 4, 5, 9, 2, 6, 5, 8]
    low = 0
    high = 8
    expected_pivot_index = 1
    result = partition(arr, low, high)
    assert result == expected_pivot_index
    assert arr[result] == 1

def test_partition_string_list():
    """Tests partition with a list of strings based on doctest example."""
    arr = ['apple', 'cherry', 'date', 'banana']
    low = 0
    high = 3
    expected_pivot_index = 2
    result = partition(arr, low, high)
    assert result == expected_pivot_index
    assert arr[result] == 'date'

def test_partition_float_list():
    """Tests partition with a list of floats based on doctest example."""
    arr = [3.1, 1.2, 5.6, 4.7]
    low = 0
    high = 3
    expected_pivot_index = 1
    result = partition(arr, low, high)
    assert result == expected_pivot_index
    assert arr[result] == 1.2

def test_partition_edge_case_already_sorted():
    """Tests partition on an already sorted list (pivot is the largest element)."""
    arr = [1, 2, 3, 4, 5]
    low = 0
    high = 4
    # Pivot is 5. All elements >= 5 are on the right (only 5 itself).
    # Expected index should be 4 (index of 5)
    result = partition(arr, low, high)
    assert result == 4
    assert arr[result] == 5

def test_partition_edge_case_reverse_sorted():
    """Tests partition on a reverse-sorted list (pivot is the smallest element)."""
    arr = [5, 4, 3, 2, 1]
    low = 0
    high = 4
    # Pivot is 1. All elements >= 1 are on the right.
    # Expected index should be 0 (index of 1)
    result = partition(arr, low, high)
    assert result == 0
    assert arr[result] == 1

def test_kth_largest_element_standard_case_integers():
    """Tests kth_largest_element with a standard list of integers."""
    arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    position = 3
    expected = 5  # Sorted descending: [9, 6, 5, 5, 5, 4, 3, 3, 2, 1, 1] -> 3rd largest is 5
    result = kth_largest_element(arr, position)
    assert result == expected

def test_kth_largest_element_k_is_one():
    """Tests kth_largest_element when position k is 1 (largest element)."""
    arr = [2, 5, 6, 1, 9, 3, 8, 4, 7, 3, 5]
    position = 1
    expected = 9
    result = kth_largest_element(arr, position)
    assert result == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import partition, kth_largest_element

def test_partition_missing_line_93_branch():
    """
    FIX: Testing the branch where arr[j] < pivot, ensuring i is not incremented.
    This covers the logic inside the loop when the condition (arr[j] >= pivot) is false.
    """
    # Setup: Test case where the pivot is large, and we expect 'i' to remain low.
    # Using a simple list where the pivot (arr[high]) is the largest.
    arr = [1, 2, 3]
    low, high = 0, 2
    # Pivot is 3.
    # j=0: arr[0]=1 < 3. i remains -1.
    # j=1: arr[1]=2 < 3. i remains -1.
    # Final swap: arr[0] becomes 3. Returns i+1 = 0.
    expected_index = 0
    result = partition(arr, low, high)
    assert result == expected_index
    # Verify the array state after partition (optional but good for debugging)
    assert arr == [3, 2, 1]

def test_partition_missing_line_95_branch():
    """
    FIX: Testing the branch where arr[j] >= pivot, ensuring i is incremented and swap occurs.
    This covers the logic inside the loop when the condition (arr[j] >= pivot) is true.
    """
    # Setup: Test case where the pivot is small, forcing many increments of i.
    arr = [5, 1, 4]
    low, high = 0, 2
    # Pivot is 4.
    # i starts at -1.
    # j=0: arr[0]=5 >= 4. i becomes 0. Swap arr[0], arr[0] (no change). arr=[5, 1, 4]
    # j=1: arr[1]=1 < 4. i remains 0.
    # Final swap: arr[1] (1) swaps with arr[2] (4). arr=[5, 4, 1]. Returns i+1 = 1.
    expected_index = 1
    result = partition(arr, low, high)
    assert result == expected_index
    assert arr == [5, 4, 1]

def test_partition_missing_line_97_branch():
    """
    FIX: Testing the final placement of the pivot element (arr[i + 1], arr[high] = arr[high], arr[i + 1]).
    This ensures the pivot ends up in its correct sorted position.
    """
    # Setup: Test case designed to push the pivot to the very end initially.
    arr = [1, 2, 3]
    low, high = 0, 2
    # Pivot is 3.
    # i starts at -1.
    # j=0: arr[0]=1 < 3. i remains -1.
    # j=1: arr[1]=2 < 3. i remains -1.
    # Final swap: arr[0] (1) swaps with arr[2] (3). arr=[3, 2, 1]. Returns i+1 = 0.
    # Wait, the logic in the source code is: arr[i + 1], arr[high] = arr[high], arr[i + 1]
    # If i=-1, this is arr[0], arr[2] = arr[2], arr[0].
    # Initial state: [1, 2, 3]. Pivot=3. i=-1.
    # After loop: i=-1.
    # Swap: arr[0], arr[2] = arr[2], arr[0] -> [3, 2, 1]. Returns 0.
    expected_index = 0
    result = partition(arr, low, high)
    assert result == expected_index
    assert arr == [3, 2, 1]

def test_kth_largest_element_edge_case_empty_list():
    """
    FIX: Testing the edge case where the input array is empty, which should return -1 based on the code.
    This covers the initial check in kth_largest_element.
    """
    # Setup: Empty list
    arr = []