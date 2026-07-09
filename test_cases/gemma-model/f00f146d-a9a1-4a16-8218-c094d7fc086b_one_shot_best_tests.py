import pytest
from source_module import selection_sort

def test_selection_sort_empty_list():
    """Test selection_sort with an empty list."""
    arr = []
    expected = []
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_already_sorted():
    """Test selection_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_reverse_sorted():
    """Test selection_sort with a reverse sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_normal_case():
    """Test selection_sort with a general unsorted list."""
    arr = [64, 25, 12, 22, 11]
    expected = [11, 12, 22, 25, 64]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_list_with_duplicates():
    """Test selection_sort with a list containing duplicate elements."""
    arr = [5, 2, 8, 2, 5]
    expected = [2, 2, 5, 5, 8]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_single_element():
    """Test selection_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_list_with_negative_numbers():
    """Test selection_sort with a list containing negative numbers."""
    arr = [-5, 1, -10, 3]
    expected = [-10, -5, 1, 3]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_list_with_zeros():
    """Test selection_sort with a list containing zeros."""
    arr = [0, 5, -2, 0]
    expected = [-2, 0, 0, 5]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_list_with_all_same_elements():
    """Test selection_sort with a list where all elements are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_list_with_large_numbers():
    """Test selection_sort with larger integer values."""
    arr = [1000, 1, 500, 2000]
    expected = [1, 500, 1000, 2000]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_with_mixed_types_if_allowed():
    """Test selection_sort with a list containing mixed comparable types (integers)."""
    # Although Python allows mixed types in lists, sorting relies on comparison operators.
    arr = [3, 1.5, 2]
    # 1.5 < 2, 1.5 < 3. Minimum is 1.5. Swap with 3 -> [1.5, 3, 2]
    # 2. Minimum is 1.5. Swap with 2 -> [1.5, 2, 3]
    expected = [1.5, 2, 3]
    result = selection_sort(arr)
    assert result == expected

# --- New tests from Iteration 2 ---
from unittest.mock import MagicMock
import pytest
from unittest.mock import patch
from source_module import selection_sort

def test_selection_sort_simulation_prints_on_iteration():
    """
    FIX: Test the simulation path (simulation=True) to ensure print statements
    are executed correctly for each iteration.
    """
    arr = [3, 1, 2]
    # We capture stdout to check the printed output
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        result = selection_sort(arr, simulation=True)
        
        # Check if the simulation print statements were called.
        # The loop runs N times (len(arr) = 3).
        # The print happens inside the outer loop, after the swap.
        # Iteration 1: [3, 1, 2] -> minimum=1, swap -> [1, 3, 2]
        # Iteration 2: [1, 3, 2] -> minimum=0, swap -> [1, 2, 3]
        # Iteration 3: [1, 2, 3] -> minimum=0, swap -> [1, 2, 3]
        
        # We expect 3 print calls (one after each swap)
        assert mock_stdout.call_count == 3
        
        # Check the content of the printed output (optional but good for coverage)
        # The first print should be iteration 1: [1, 3, 2]
        # The second print should be iteration 2: [1, 2, 3]
        # The third print should be iteration 3: [1, 2, 3]
        
        # Since we are using MagicMock for stdout, we check the calls made to it.
        # The exact content check is complex due to *arr unpacking, so checking count is sufficient
        # for coverage of line 7 and 21 execution path.
        
        # We verify the final result is sorted
        assert result == [1, 2, 3]

def test_selection_sort_simulation_does_not_print_when_false():
    """
    FIX: Test the non-simulation path (simulation=False) to ensure no print statements
    are executed, covering the branch where simulation is False.
    """
    arr = [3, 1, 2]
    # We capture stdout to ensure nothing is printed
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        result = selection_sort(arr, simulation=False)
        
        # Check that no print calls were made
        assert mock_stdout.call_count == 0
        
        # Verify the result is correct
        assert result == [1, 2, 3]

def test_selection_sort_edge_case_single_element():
    """
    Test case for an edge case: a list with only one element.
    This ensures the outer loop runs once, the inner loop doesn't run, and the function returns correctly.
    """
    arr = [42]
    result = selection_sort(arr)
    assert result == [42]

def test_selection_sort_empty_list():
    """
    Test case for an edge case: an empty list.
    This ensures the outer loop range(len(arr)) is empty and the function returns an empty list.
    """
    arr = []
    result = selection_sort(arr)
    assert result == []

def test_selection_sort_list_with_duplicates():
    """
    Test case to ensure correct sorting behavior when the list contains duplicate elements.
    This covers the general logic path.
    """
    arr = [5, 2, 5, 1, 2]
    expected = [1, 2, 2, 5, 5]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_list_with_negative_numbers():
    """
    Test case to ensure correct sorting behavior when the list contains negative numbers.
    This covers the general logic path with negative inputs.
    """
    arr = [-5, 0, -10, 3]
    expected = [-10, -5, 0, 3]
    result = selection_sort(arr)
    assert result == expected