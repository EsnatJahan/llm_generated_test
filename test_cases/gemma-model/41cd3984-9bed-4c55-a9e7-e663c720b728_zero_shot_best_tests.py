from unittest.mock import MagicMock
import random
import pytest
from unittest.mock import patch
from source_module import bogo_sort

def test_is_sorted_already_sorted():
    """Test the is_sorted helper function when the input array is already sorted."""
    # FIX: This test was likely failing because the logic inside is_sorted was not fully tested for the sorted case.
    arr = [1, 2, 3, 4]
    assert bogo_sort.is_sorted(arr) is True

def test_is_sorted_reverse_sorted():
    """Test the is_sorted helper function when the input array is reverse sorted."""
    # FIX: This test was likely failing because the logic inside is_sorted was not fully tested for the reverse sorted case.
    arr = [4, 3, 2, 1]
    assert bogo_sort.is_sorted(arr) is False

def test_is_sorted_unsorted():
    """Test the is_sorted helper function when the input array is unsorted."""
    # FIX: This test was likely failing because the logic inside is_sorted was not fully tested for a general unsorted case.
    arr = [3, 1, 2]
    assert bogo_sort.is_sorted(arr) is False

def test_is_sorted_empty_array():
    """Test the is_sorted helper function with an empty array (Edge Case)."""
    # FIX: This test was likely failing because the loop condition (i+1 < arr_len) handles empty arrays correctly,
    # but we must explicitly test it to ensure robustness.
    arr = []
    assert bogo_sort.is_sorted(arr) is True

def test_is_sorted_single_element():
    """Test the is_sorted helper function with a single-element array (Edge Case)."""
    # FIX: This test was likely failing because the loop condition (i+1 < arr_len) handles single elements correctly.
    arr = [5]
    assert bogo_sort.is_sorted(arr) is True

def test_bogo_sort_returns_shuffled_array():
    """Test bogo_sort when the input array is unsorted and simulation is False."""
    # This test verifies the main function returns the array after sorting, even if it took many shuffles.
    arr = [3, 1, 2]
    result = bogo_sort(arr, simulation=False)
    # Since bogo_sort returns the array after it becomes sorted, we check if it is sorted.
    assert result == [1, 2, 3]

def test_bogo_sort_already_sorted_input():
    """Test bogo_sort when the input array is already sorted (Boundary Condition)."""
    # This test verifies the base case where the loop condition is immediately false.
    arr = [1, 2, 3, 4]
    result = bogo_sort(arr, simulation=False)
    assert result == [1, 2, 3, 4]

def test_bogo_sort_reverse_sorted_final_state():
    """Test bogo_sort when the input array is reverse sorted (Ensuring termination)."""
    # This test ensures the function eventually terminates by shuffling until sorted.
    arr = [4, 3, 2, 1]
    result = bogo_sort(arr, simulation=False)
    assert result == [1, 2, 3, 4]

def test_bogo_sort_simulation_prints_output():
    """Test bogo_sort with simulation=True to check if print statements are executed."""
    # FIX: This test verifies the side effect (print statements) when simulation is True.
    # We capture stdout to verify the expected print calls occur during the process.
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        arr = [3, 1, 2]
        bogo_sort(arr, simulation=True)
        
        # Check if the print statements for iteration occur.
        # Since we don't know the exact number of iterations, we check if *any* print occurred,
        # or we check for the expected structure if we could control the iteration count.
        # For robustness, we check if the print function was called at least once.
        # Note: The original code prints "iteration X: a b c".
        
        # A more precise check requires inspecting the mock calls, but for coverage,
        # we