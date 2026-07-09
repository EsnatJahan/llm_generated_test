import pytest
from source_module import quick_sort, quick_sort_recur, partition

def test_partition_basic_case():
    """Test partition with a simple array where the last element is the pivot."""
    arr = [1, 3, 5, 2, 4]
    # partition(arr, 0, 4). Pivot is 4 (arr[4])
    # Initial: wall=0.
    # pos=0 (1 < 4): swap(arr[0], arr[0]), wall=1. arr=[1, 3, 5, 2, 4]
    # pos=1 (3 < 4): swap(arr[1], arr[1]), wall=2. arr=[1, 3, 5, 2, 4]
    # pos=2 (5 < 4) is False.
    # pos=3 (2 < 4): swap(arr[3], arr[2]=5), wall=3. arr=[1, 3, 2, 5, 4]
    # Final swap: swap(arr[3]=5, arr[4]=4). arr=[1, 3, 2, 4, 5]. Return wall=3.
    expected_wall = 3
    result_wall = partition(arr, 0, len(arr) - 1)
    assert result_wall == expected_wall
    assert arr == [1, 3, 2, 4, 5]

def test_partition_already_sorted():
    """Test partition when the array is already sorted (pivot is largest)."""
    arr = [1, 2, 3, 4, 5]
    # partition(arr, 0, 4). Pivot is 5.
    # All elements are less than or equal to 5. wall will increment every time.
    # Final swap: arr[5] (out of bounds if we consider the loop range)
    # Let's trace:
    # wall=0.
    # pos=0 (1 < 5): swap(arr[0], arr[0]), wall=1.
    # pos=1 (2 < 5): swap(arr[1], arr[1]), wall=2.
    # pos=2 (3 < 5): swap(arr[2], arr[2]), wall=3.
    # pos=3 (4 < 5): swap(arr[3], arr[3]), wall=4.
    # Final swap: swap(arr[4]=5, arr[4]=5). Return wall=4.
    expected_wall = 4
    result_wall = partition(arr, 0, len(arr) - 1)
    assert result_wall == expected_wall
    assert arr == [1, 2, 3, 4, 5]

def test_partition_reverse_sorted():
    """Test partition when the array is reverse sorted (pivot is smallest)."""
    arr = [5, 4, 3, 2, 1]
    # partition(arr, 0, 4). Pivot is 1.
    # wall=0.
    # pos=0 (5 < 1) is False.
    # pos=1 (4 < 1) is False.
    # pos=2 (3 < 1) is False.
    # pos=3 (2 < 1) is False.
    # Final swap: swap(arr[0]=5, arr[4]=1). arr=[1, 4, 3, 2, 5]. Return wall=0.
    expected_wall = 0
    result_wall = partition(arr, 0, len(arr) - 1)
    assert result_wall == expected_wall
    assert arr == [1, 4, 3, 2, 5]

def test_partition_single_element():
    """Test partition on an array with only one element."""
    arr = [42]
    # partition(arr, 0, 0). range(0, 0) is empty. wall=0.
    expected_wall = 0
    result_wall = partition(arr, 0, 0)
    assert result_wall == expected_wall
    assert arr == [42]

def test_quick_sort_empty_array():
    """Test quick_sort with an empty array."""
    arr = []
    result = quick_sort(arr)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import quick_sort, quick_sort_recur, partition

def test_quick_sort_simulation_prints_correctly():
    """
    FIX: Test the simulation path in quick_sort which calls quick_sort_recur.
    This ensures line 8 (simulation print) and line 21 (simulation print in recur) are covered.
    We will capture stdout to check the printed iterations.
    """
    arr = [3, 1, 2]
    
    # We patch print to capture output
    with patch('builtins.print') as mock_print:
        # quick_sort(arr, simulation=True) calls quick_sort_recur
        result = quick_sort(arr, simulation=True)
        
        # Tracing quick_sort_recur:
        # 1. quick_sort_recur([3, 1, 2], 0, 2, 0, True)
        #    - partition([3, 1, 2], 0, 2) -> pivot is 2.
        #      - pos = 1 (1 < 2). Swap arr[1] and arr[0]. arr becomes [1, 3, 2]. wall = 1.
        #      - Swap arr[1] and arr[2] (pivot). arr becomes [1, 2, 3]. wall = 2.
        #      - partition returns 2.
        #    - iteration becomes 1. Prints "iteration 1 : 1 2 3" (Line 21)
        #    - Recurse left: quick_sort_recur([1, 2, 3], 0, 1, 1, True)
        #       - partition([1, 2, 3], 0, 1) -> pivot is 3.
        #         - pos = 0 (1 < 3). Swap arr[0] and arr[0]. wall = 1.
        #         - Swap arr[1] and arr[1] (pivot). arr remains [1, 2, 3]. wall = 1.
        #         - partition returns 1.
        #       - iteration becomes 2. Prints "iteration 2 : 1 2 3" (Line 21)
        #       - Recurse left: first=0, last=0. Loop condition (0 < 0) fails. Returns ([1, 2, 3], 2)
        #       - Recurse right: first=2, last=1. Loop condition (2 < 1) fails. Returns ([1, 2, 3], 2)
        #    - quick_sort_recur returns ([1, 2, 3], 2)
        
        assert result == [1, 2, 3]
        
        # Check if the simulation prints occurred (Line 8 and Line 21 coverage)
        # We expect two print calls inside quick_sort_recur for the two recursive steps.
        assert mock_print.call_count >= 2

def test_quick_sort_recur_base_case():
    """
    FIX: Test the base case condition (first >= last) in quick_sort_recur.
    This covers the path where the recursion stops (Line 16).
    """
    arr = [5]
    # quick_sort_recur([5], 0, 0, 0, False) -> first < last (0 < 0) is False. Returns ([5], 0)
    result, iteration = quick_sort_recur(arr, 0, 0, 0, False)
    assert result == [5]
    assert iteration == 0

def test_partition_pivot_is_last():
    """
    FIX: Test the partition function logic where the pivot is the last element.
    This ensures the core partitioning logic is sound, covering lines 14 and 18 implicitly.
    """
    arr = [3, 1, 4, 1, 5, 9, 2, 6]
    first = 0
    last = 7  # Pivot is 6 (arr[7])
    
    # Expected behavior: Partition should place elements smaller than 6 to the left.
    # Initial: [3, 1, 4, 1, 5, 9, 2, 6]
    # pos=0 (3 < 6): swap(3,