import pytest
from source_module import strand_sort
import operator

def test_strand_sort_normal_ascending():
    """Tests strand_sort with a standard list in ascending order."""
    arr = [4, 2, 5, 3, 0, 1]
    expected = [0, 1, 2, 3, 4, 5]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_normal_descending():
    """Tests strand_sort with a standard list in descending order."""
    arr = [4, 2, 5, 3, 0, 1]
    expected = [5, 4, 3, 2, 1, 0]
    result = strand_sort(arr, reverse=True)
    assert result == expected

def test_strand_sort_empty_list():
    """Tests strand_sort with an empty input list."""
    arr = []
    expected = []
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_single_element():
    """Tests strand_sort with a list containing a single element."""
    arr = [42]
    expected = [42]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_already_sorted_ascending():
    """Tests strand_sort when the input list is already sorted ascending."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = strand_sort(arr)
    assert result == expected

def test_strand_sort_already_sorted_descending():
    """Tests strand_sort when the input list is already sorted descending."""
    arr = [5, 4, 3, 2, 1]
    expected = [5, 4, 3, 2, 1]
    result = strand_sort(arr, reverse=True)
    assert result == expected

def test_strand_sort_with_duplicates():
    """Tests strand_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 2]
    # Based on the logic, the expected output depends on the specific implementation details
    # For [3, 1, 3, 2] ascending:
    # 1. sublist starts with [3]. arr=[1, 3, 2]
    # 2. 1 < 3 (operator.lt), sublist=[3, 1]. arr=[3, 2]
    # 3. 3 > 1 (operator.lt), sublist=[3, 1, 3]. arr=[2]
    # 4. 2 < 3 (operator.lt), sublist=[3, 1, 3, 2]. arr=[]
    # Final sublist: [3, 1, 3, 2]. solution=[].
    # Merging: solution becomes [1, 2, 3, 3] (if we trace the merge logic carefully, which is complex)
    # Given the provided doctest examples only use unique numbers, we rely on the structure derived from the logic.
    # Let's test against a known outcome if possible, or trace the expected behavior for this specific implementation.
    # Since the implementation modifies `arr` in place via `pop(0)` and `pop(i)`, we must ensure the final result is sorted.
    
    # Tracing [3, 1, 3, 2] ascending (operator.lt):
    # 1. sublist = [3]. arr = [1, 3, 2]
    # 2. item=1. 1 < 3. sublist = [3, 1]. arr = [3, 2]
    # 3. item=3. 3 > 1. sublist = [3, 1, 3]. arr = [2]
    # 4. item=2. 2 < 3. sublist = [3, 1, 3, 2]. arr = []
    # solution = [3, 1, 3, 2]
    # Final result should be the sorted version of the elements, which is [1, 2, 3, 3]
    expected = [1, 2, 3, 3]
    result = strand_