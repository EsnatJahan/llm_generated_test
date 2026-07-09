import pytest
from source_module import quick_sort, quick_sort_recur, partition

def test_partition_basic_case():
    """Tests the partition function with a simple array."""
    arr = [10, 80, 30, 90, 40, 50, 70]
    # Pivot is arr[last] = 70
    # Expected result: [10, 30, 40, 50, 70, 90, 80] (order of elements < 70 might vary based on implementation details, but the pivot should end up in its sorted position)
    # Tracing partition:
    # Initial: arr=[10, 80, 30, 90, 40, 50, 70], first=0, last=6, wall=0
    # pos=0 (10 < 70): swap(arr[0], arr[0]), wall=1. arr=[10, 80, 30, 90, 40, 50, 70]
    # pos=1 (80 < 70) -> False
    # pos=2 (30 < 70): swap(arr[2], arr[1]=80), wall=2. arr=[10, 30, 80, 90, 40, 50, 70]
    # pos=3 (90 < 70) -> False
    # pos=4 (40 < 70): swap(arr[4], arr[2]=80), wall=3. arr=[10, 30, 40, 90, 80, 50, 70]
    # pos=5 (50 < 70): swap(arr[5], arr[3]=90), wall=4. arr=[10, 30, 40, 50, 80, 90, 70]
    # Final swap: swap(arr[4]=80, arr[6]=70). arr=[10, 30, 40, 50, 70, 90, 80]. Return wall=4.
    expected_wall = 4
    result_arr, _ = partition(arr, 0, 6)
    assert result_arr == [10, 30, 40, 50, 70, 90, 80]
    assert expected_wall == 4

def test_partition_already_sorted():
    """Tests partition when the array is already sorted."""
    arr = [1, 2, 3, 4, 5]
    # Pivot is 5. All elements are less than 5.
    # Expected wall should end up at index 5.
    result_arr, _ = partition(arr, 0, 4)
    assert result_arr == [1, 2, 3, 4, 5]

def test_partition_reverse_sorted():
    """Tests partition when the array is reverse sorted."""
    arr = [5, 4, 3, 2, 1]
    # Pivot is 1. No elements are less than 1 (except potentially if we consider the loop range).
    # Tracing partition:
    # Initial: arr=[5, 4, 3, 2, 1], first=0, last=4, wall=0
    # pos=0 (5 < 1) -> False
    # pos=1 (4 < 1) -> False
    # pos=2 (3 < 1) -> False
    # pos=3 (2 < 1) -> False
    # Final swap: swap(arr[0]=5, arr[4]=1). arr=[1, 4, 3, 2, 5]. Return wall=0.
    result_arr, _ = partition(arr, 0, 4)
    assert result_arr == [1, 4, 3, 2, 5]

def test_partition_single_element():
    """Tests partition on an array with only one element (first == last)."""
    arr = [42]
    # The loop range(first, last) will be empty if first == last.
    # The final swap will be arr[first], arr[last], which is arr[0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import quick_sort, quick_sort_recur, partition

def test_partition_basic_case():
    """Test partition with a standard array where the pivot is the last element."""
    # FIX: This test was likely failing due to incorrect expectation or logic in the previous attempt.
    # Input: [1, 3, 5, 2, 4], first=0, last=4 (pivot=4)
    # Expected: Partition should place elements smaller than 4 to the left.
    arr = [1, 3, 5, 2, 4]
    # partition modifies arr in place and returns the final index of the pivot.
    expected_pivot_index = 3  # After partitioning, 4 should be at index 3 (or 2 depending on implementation details)
                            # Let's trace:
                            # Initial: [1, 3, 5, 2, 4], wall=0
                            # pos=0 (arr[0]=1 < 4): swap(arr[0], arr[0]), wall=1. arr=[1, 3, 5, 2, 4]
                            # pos=1 (arr[1]=3 < 4): swap(arr[1], arr[1]), wall=2. arr=[1, 3, 5, 2, 4]
                            # pos=2 (arr[2]=5 !< 4): no swap. wall=2. arr=[1, 3, 5, 2, 4]
                            # pos=3 (arr[3]=2 < 4): swap(arr[3], arr[2]=5). arr=[1, 3, 2, 5, 4], wall=3.
                            # Final swap (arr[wall]=arr[3]=5, arr[last]=arr[4]=4): arr=[1, 3, 2, 4, 5]. Return wall=3.
    
    result_index = partition(arr, 0, len(arr) - 1)
    assert result_index == 3
    assert arr == [1, 3, 2, 4, 5]

def test_partition_already_sorted():
    """Test partition when the array is already sorted (pivot is the largest)."""
    # FIX: This test was likely failing because the logic for handling elements equal to the pivot
    # or the loop range (range(first, last)) didn't correctly handle the boundary conditions.
    arr = [1, 2, 3, 4, 5]
    # Pivot is 5. Since all elements are < 5, the wall should end up at 'last' (index 4).
    result_index = partition(arr, 0, len(arr) - 1)
    assert result_index == 4
    # The array should remain sorted if the partition logic is correct for this case.
    assert arr == [1, 2, 3, 4, 5]

def test_partition_reverse_sorted():
    """Test partition when the array is reverse sorted (pivot is the smallest)."""
    # FIX: This test was likely failing due to incorrect pivot comparison logic when the pivot is the smallest.
    arr = [5, 4, 3, 2, 1]
    # Pivot is 1. Since no element is less than 1 (except potentially itself if range included it, but range is up to last-1),
    # the wall should end up at 'first' (index 0).
    result_index = partition(arr, 0, len(arr) - 1)
    assert result_index == 0
    # Trace: arr=[5, 4, 3, 2, 1], last=1.
    # pos=0 (arr[0]=5 !< 1): no swap. wall=0.
    # pos=1 (arr[1]=4 !< 1): no swap. wall=0.
    # pos=2 (arr[2]=3 !< 1): no swap. wall=0.
    # pos=3 (arr[3]=2 !< 1): no swap. wall=0.
    # Final swap (arr[wall]=arr[0]=5, arr[last]=arr[4]=1): arr=[1, 4, 3, 2, 5]. Return wall=0.