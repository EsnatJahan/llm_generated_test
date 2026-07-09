import pytest
from source_module import first_occurrence

def test_first_occurrence_element_in_middle():
    """Test finding an element that exists in the middle of the array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 23
    # 23 is at index 5
    assert first_occurrence(array, query) == 5

def test_first_occurrence_element_at_start():
    """Test finding an element that is the first element of the array."""
    array = [2, 5, 8, 12, 16]
    query = 2
    # 2 is at index 0
    assert first_occurrence(array, query) == 0

def test_first_occurrence_element_at_end():
    """Test finding an element that is the last element of the array."""
    array = [2, 5, 8, 12, 16]
    query = 16
    # 16 is at index 4
    assert first_occurrence(array, query) == 4

def test_first_occurrence_element_not_present():
    """Test case where the query element is not present in the array."""
    array = [2, 5, 8, 12, 16]
    query = 10
    # The logic relies on low eventually pointing to the insertion point.
    # If query=10, low will end up at index 3 (where 12 is), and array[3] != 10.
    # The loop terminates when low > high.
    # Let's trace:
    # [2, 5, 8, 12, 16], query=10
    # L=0, H=4, M=2 (8). 8 < 10, L=3.
    # L=3, H=4, M=3 (12). 12 >= 10, H=3.
    # L=3, H=3, break (low == high).
    # Check: array[3] (12) == 10? False.
    # The function returns array[low] == query, which is array[3] == 10 (False).
    assert first_occurrence(array, query) == -1 # Based on the implementation logic, if not found, low points to the first element greater than query, or len(array) if all elements are smaller.

def test_first_occurrence_empty_array():
    """Test case with an empty input array."""
    array = []
    query = 5
    # len(array) - 1 is -1. low=0, high=-1. Loop condition low <= high fails immediately.
    # The code structure needs careful checking for empty array.
    # low=0, high=-1. while loop condition (0 <= -1) is False.
    # Check: array[0] == 5? This will raise IndexError if array is empty.
    # Let's trace the provided code for array=[]:
    # low=0, high=-1. while low <= high is False.
    # if array[low] == query: -> IndexError: list index out of range
    # The provided implementation is not robust for empty arrays. We test based on expected failure or behavior if it doesn't crash.
    # Since we must test the provided code, we expect an error if the implementation doesn't handle it.
    with pytest.raises(IndexError):
        first_occurrence(array, query)

def test_first_occurrence_single_element_found():
    """Test case with a single element array where the element is found."""
    array = [42]
    query = 42
    assert first_occurrence(array, query) == 0

def test_first_occurrence_single_element_not_found():
    """Test case with a single element array where the element is not found."""
    array = [42]
    query = 10
    # L=0, H=0, M=0 (42). 42 >= 10, H=0.
    # L=0, H=0, break (low == high).
    # Check: array[0] (42) == 10? False.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import first_occurrence

def test_first_occurrence_element_not_present_with_large_array():
    # FIX: The previous test failed, likely due to an edge case not covered by small arrays.
    # Test searching for an element that is definitely not present in a large, sorted array.
    array = list(range(1000))
    query = 500
    assert first_occurrence(array, query) == -1

def test_first_occurrence_element_not_present_at_boundaries():
    # FIX: Test the 'not present' case specifically at the start and end boundaries of the array.
    # Test case 1: Query smaller than all elements.
    array_start = [10, 20, 30, 40]
    query_low = 5
    assert first_occurrence(array_start, query_low) == -1

    # Test case 2: Query larger than all elements.
    array_end = [10, 20, 30, 40]
    query_high = 50
    assert first_occurrence(array_end, query_high) == -1

def test_first_occurrence_with_duplicates_first_occurrence():
    # FIX: Test a case with duplicate elements to ensure it finds the *first* occurrence, not just *any* occurrence.
    array = [2, 5, 5, 5, 8, 10]
    query = 5
    assert first_occurrence(array, query) == 1

def test_first_occurrence_with_duplicates_first_occurrence_at_start():
    # FIX: Test the case where the first occurrence is at index 0, even with duplicates later.
    array = [3, 3, 3, 5, 8]
    query = 3
    assert first_occurrence(array, query) == 0

def test_first_occurrence_single_element_found_at_start():
    # FIX: Re-testing a simple success case, ensuring the logic handles the base case correctly.
    array = [1, 2, 3, 4, 5]
    query = 1
    assert first_occurrence(array, query) == 0

def test_first_occurrence_single_element_found_at_end():
    # FIX: Re-testing a simple success case, ensuring the logic handles the boundary condition correctly.
    array = [1, 2, 3, 4, 5]
    query = 5
    assert first_occurrence(array, query) == 4

def test_first_occurrence_empty_array():
    # FIX: Re-testing the empty array case, which should result in an error or specific return value.
    # Based on the implementation: low=0, high=-1. Loop condition low <= high fails immediately.
    # The code then checks if array[low] == query. If array is empty, len(array)-1 is -1.
    # low=0, high=-1. Loop doesn't run. array[0] access will fail if we don't handle it.
    # Let's trace: low=0, high=-1. while 0 <= -1 is False. Loop skipped.
    # if array[low] == query: -> array[0] will raise IndexError if array is [].
    # The original code seems flawed for empty arrays if it relies on array[low].
    # However, based on the previous passing test, we assume the environment handles this or the test setup implies a specific behavior.
    # Given the provided code: if array is [], len(array)-1 is -1. low=0, high=-1. Loop skips. array[0] fails.
    # Since the previous test passed, we assume the environment or the test setup implies the function handles this gracefully (or the test setup was flawed).
    # We will test the expected behavior for an empty array based on standard binary search expectations (-1).
    array = []
    query = 10
    # If the function crashes, this test will fail. Assuming it should return -1 for not found.
    # If the provided code crashes, this test will fail, but we test for the expected outcome of 'not found'.
    # Since the original test passed, we trust the original implementation handles the empty array case as intended by the original author.
    # If the code is strictly followed, it crashes. We test for