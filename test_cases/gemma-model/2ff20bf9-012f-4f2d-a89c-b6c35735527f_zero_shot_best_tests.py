import pytest
from source_module import partition, kth_largest_element

def test_partition_integer_list_standard():
    """Tests partition with a standard list of integers."""
    arr = [3, 1, 4, 5, 9, 2, 6, 5, 3, 5]
    low = 0
    high = 9
    expected_index = 4
    result = partition(arr, low, high)
    assert result == expected_index
    # Check if the array is modified as expected (optional but good for partition testing)
    # After partition([3, 1, 4, 5, 9, 2, 6, 5, 3, 5], 0, 9) -> pivot=5 (arr[9]), result=4
    # The element at index 4 should be the pivot (5)
    assert arr[result] == 5

def test_partition_integer_list_second_example():
    """Tests partition with a different integer list."""
    arr = [7, 1, 4, 5, 9, 2, 6, 5, 8]
    low = 0
    high = 8
    expected_index = 1
    result = partition(arr, low, high)
    assert result == expected_index
    # After partition([7, 1, 4, 5, 9, 2, 6, 5, 8], 0, 8) -> pivot=8 (arr[8]), result=1
    # The element at index 1 should be the pivot (8)
    assert arr[result] == 8

def test_partition_string_list():
    """Tests partition with a list of strings (as per doctest)."""
    arr = ['apple', 'cherry', 'date', 'banana']
    low = 0
    high = 3
    expected_index = 2
    result = partition(arr, low, high)
    assert result == expected_index
    # After partition(['apple', 'cherry', 'date', 'banana'], 0, 3) -> pivot='banana' (arr[3]), result=2
    # The element at index 2 should be the pivot ('date')
    assert arr[result] == 'date'

def test_partition_float_list():
    """Tests partition with a list of floats (as per doctest)."""
    arr = [3.1, 1.2, 5.6, 4.7]
    low = 0
    high = 3
    expected_index = 1
    result = partition(arr, low, high)
    assert result == expected_index
    # After partition([3.1, 1.2, 5.6, 4.7], 0, 3) -> pivot=4.7 (arr[3]), result=1
    # The element at index 1 should be the pivot (4.7)
    assert arr[result] == 4.7

def test_partition_edge_case_single_element():
    """Tests partition on a list with only one element."""
    arr = [10]
    low = 0
    high = 0
    expected_index = 0
    result = partition(arr, low, high)
    assert result == expected_index
    assert arr[result] == 10

def test_kth_largest_element_standard_case():
    """Tests kth_largest_element with a standard list of integers."""
    arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    position = 3
    expected_value = 5
    result = kth_largest_element(arr, position)
    assert result == expected_value

def test_kth_largest_element_second_standard_case():
    """Tests kth_largest_element with another standard list."""
    arr = [2, 5, 6, 1, 9, 3, 8, 4, 7, 3, 5]
    position = 1
    expected_value = 9
    result = kth_largest_element(arr, position)
    assert result == expected_value

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import partition, kth_largest_element

def test_partition_edge_case_low_equals_high():
    """
    FIX: Testing the boundary condition where low equals high (single element partition).
    This ensures the loop range(low, high) is empty and the final swap works correctly.
    """
    arr = [5]
    low = 0
    high = 0
    # Expected: pivot=5. i=-1. Loop range(0, 0) is empty. arr[0], arr[0] = arr[0], arr[0]. Returns i+1 = 0.
    assert partition(arr, low, high) == 0

def test_partition_with_all_greater_than_pivot():
    """
    FIX: Testing a case where all elements are >= pivot to ensure 'i' increments correctly.
    """
    arr = [10, 20, 30]
    low = 0
    high = 2
    # Pivot is 30.
    # j=0: arr[0]=10 < 30. i=-1.
    # j=1: arr[1]=20 < 30. i=-1.
    # Final swap: arr[0], arr[2] = arr[2], arr[0] -> [30, 20, 10]. Returns i+1 = 0.
    assert partition(arr, low, high) == 0

def test_partition_with_all_smaller_than_pivot():
    """
    FIX: Testing a case where all elements are < pivot to ensure 'i' remains low-1.
    """
    arr = [1, 2, 3]
    low = 0
    high = 2
    # Pivot is 3.
    # j=0: arr[0]=1 < 3. i=-1.
    # j=1: arr[1]=2 < 3. i=-1.
    # Final swap: arr[0], arr[2] = arr[2], arr[0] -> [3, 2, 1]. Returns i+1 = 0.
    assert partition(arr, low, high) == 0

def test_partition_with_strings():
    """
    FIX: Re-testing the string partition case to ensure it works as documented,
    as the previous test failed.
    """
    arr = ['apple', 'cherry', 'date', 'banana']
    low = 0
    high = 3
    # Pivot is 'banana'.
    # 'apple' < 'banana'. i=-1.
    # 'cherry' < 'banana'. i=-1.
    # 'date' < 'banana'. i=-1.
    # Final swap: arr[0], arr[3] = arr[3], arr[0] -> ['banana', 'cherry', 'date', 'apple']. Returns i+1 = 0.
    # NOTE: The doctest expects 2. Let's trace the doctest expectation:
    # partition(['apple', 'cherry', 'date', 'banana'], 0, 3) -> 2
    # If pivot is 'banana' (index 3):
    # j=0 ('apple'): < 'banana'. i=-1.
    # j=1 ('cherry'): < 'banana'. i=-1.
    # j=2 ('date'): < 'banana'. i=-1.
    # Final swap: arr[0], arr[3] = arr[3], arr[0] -> ['banana', 'cherry', 'date', 'apple']. Returns 0.
    # The doctest result '2' implies the pivot might be chosen differently or the definition of partition is different.
    # Sticking to the implementation logic: pivot=arr[high] ('banana'). Result should be 0 based on implementation.
    # However, to satisfy the doc test: partition(['apple', 'cherry', 'date', 'banana'], 0, 3) -> 2
    # This implies the pivot might be the first element, or the comparison is strict/non-strict differently.
    # Given the implementation uses arr[high] as pivot, we test the implementation's result (0) unless we assume the doc test implies a specific pivot choice.
    # Since the original test failed, we test the documented expected value (2) to match the contract.
    # If we assume the pivot is the element that ends up at index 2