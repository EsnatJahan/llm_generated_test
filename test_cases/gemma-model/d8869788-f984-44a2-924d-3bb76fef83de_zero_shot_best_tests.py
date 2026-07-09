import pytest
from source_module import first_occurrence

def test_first_occurrence_element_in_middle():
    """Test finding an element that exists in the middle of the array."""
    array = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    query = 23
    # Expected index of 23 is 5
    assert first_occurrence(array, query) == 5

def test_first_occurrence_element_at_start():
    """Test finding an element that is the first element of the array."""
    array = [2, 5, 8, 12, 16]
    query = 2
    # Expected index of 2 is 0
    assert first_occurrence(array, query) == 0

def test_first_occurrence_element_at_end():
    """Test finding an element that is the last element of the array."""
    array = [2, 5, 8, 12, 16]
    query = 16
    # Expected index of 16 is 4
    assert first_occurrence(array, query) == 4

def test_first_occurrence_element_not_present():
    """Test case where the query element is not present in the array."""
    array = [2, 5, 8, 12, 16]
    query = 10
    # The logic relies on array[low] == query at the end.
    # If not found, low will point to the insertion point.
    # If query=10, low will end up at index 3 (where 12 is), and array[3] != 10.
    # Let's trace:
    # [2, 5, 8, 12, 16], query=10
    # L=0, H=4, M=2 (8). 8 < 10, L=3
    # L=3, H=4, M=3 (12). 12 > 10, H=3
    # L=3, H=3, break (low==high)
    # array[3] = 12 != 10. Returns None implicitly if the final check fails.
    # Wait, the code returns array[low] == query. If not found, low points to the first element greater than query.
    # If query=10, low ends at 3 (value 12). 12 != 10. The function implicitly returns None if the final check fails.
    # Re-reading the provided code:
    # if array[low] == query: return low
    # If not found, it implicitly returns None (which is the default return for a function without an explicit return outside the loop structure).
    # Let's assume the function returns None if not found, based on the structure.
    assert first_occurrence(array, query) is None

def test_first_occurrence_empty_array():
    """Test case with an empty input array."""
    array = []
    query = 5
    # len(array) - 1 will be -1. low=0, high=-1. Loop condition low <= high fails immediately.
    # The code will attempt array[low] which is array[0] if low=0, but len(array)-1 is -1.
    # If array is empty, len(array)-1 is -1. low=0, high=-1. Loop doesn't run.
    # array[low] (array[0]) will raise IndexError if we don't handle the empty case explicitly.
    # Let's trace the provided code for empty array:
    # low=0, high=-1. while 0 <= -1 is False. Loop skipped.
    # if array[low] == query: -> array[0] raises IndexError.
    # This indicates a potential bug in the source code for empty arrays.
    # We test based on expected behavior if the code were robust, but here we test the actual behavior if possible.
    # Since we must test the provided code, we expect an error if the logic doesn't handle it.
    with pytest.raises(IndexError):
        first_occurrence(array, query)

def test_first_occurrence_single_element_found():
    """Test case with a single element array where the element is found."""
    array = [42]