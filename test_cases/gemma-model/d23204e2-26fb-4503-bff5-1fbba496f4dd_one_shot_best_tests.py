import pytest
import random
from source_module import _partition, quick_select, median

def test_partition_basic_case():
    """Test _partition with a mix of elements."""
    data = [3, 1, 4, 1, 5, 9, 2, 6]
    # Pivot = 4
    # less: [3, 1, 1, 2]
    # equal: [4]
    # greater: [5, 9, 6]
    less, equal, greater = _partition(data, 4)
    assert less == [3, 1, 1, 2]
    assert equal == [4]
    assert greater == [5, 9, 6]

def test_partition_all_less():
    """Test _partition when all elements are less than the pivot."""
    data = [1, 2, 3]
    # Pivot = 5
    less, equal, greater = _partition(data, 5)
    assert less == [1, 2, 3]
    assert equal == []
    assert greater == []

def test_partition_all_greater():
    """Test _partition when all elements are greater than the pivot."""
    data = [6, 7, 8]
    # Pivot = 5
    less, equal, greater = _partition(data, 5)
    assert less == []
    assert equal == []
    assert greater == [6, 7, 8]

def test_partition_with_equal_elements():
    """Test _partition when there are elements equal to the pivot."""
    data = [5, 2, 5, 8, 5]
    # Pivot = 5
    less, equal, greater = _partition(data, 5)
    assert less == [2]
    assert equal == [5, 5, 5]
    assert greater == [8]

def test_partition_empty_list():
    """Test _partition with an empty list."""
    data = []
    less, equal, greater = _partition(data, 5)
    assert less == []
    assert equal == []
    assert greater == []

def test_quick_select_known_case_1():
    """Test quick_select using a known case from doctests."""
    items = [2, 4, 5, 7, 899, 54, 32]
    index = 5
    # Expected result: 54
    result = quick_select(items, index)
    assert result == 54

def test_quick_select_known_case_2():
    """Test quick_select using another known case from doctests."""
    items = [2, 4, 5, 7, 899, 54, 32]
    index = 1
    # Expected result: 4
    result = quick_select(items, index)
    assert result == 4

def test_quick_select_known_case_3():
    """Test quick_select with reverse sorted list."""
    items = [5, 4, 3, 2]
    index = 2
    # Expected result: 4
    result = quick_select(items, index)
    assert result == 4

def test_quick_select_known_case_4():
    """Test quick_select with a different unsorted list."""
    items = [3, 5, 7, 10, 2, 12]
    index = 3
    # Expected result: 7
    result = quick_select(items, index)
    assert result == 7

def test_quick_select_invalid_index_too_large():
    """Test quick_select with an index out of bounds (too large)."""
    items = [1, 2, 3]
    index = 3  # len is 3, valid indices are 0, 1, 2
    result = quick_select(items, index)
    assert result is None

def test_quick_select_invalid_index_negative():
    """Test quick_select with a negative index."""
    items = [1, 2, 3]
    index = -1
    result = quick_select(items, index)
    assert result is None

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import Mock
import pytest
from unittest.mock import patch
from source_module import quick_select, median, _partition

def test_quick_select_invalid_index():
    """
    FIX: Test the invalid input handling for quick_select where index is out of bounds.
    The code checks if index >= len(items) or index < 0 and returns None.
    """
    items = [1, 2, 3]
    assert quick_select(items, 3) is None
    assert quick_select(items, -1) is None

def test_quick_select_pivot_is_equal_to_target():
    """
    FIX: Test the branch where the pivot value is exactly the element we are looking for.
    This should hit the condition: if m <= index < m + count: return pivot
    We need to mock random.randint to ensure a specific pivot is chosen, or rely on
    the fact that if the pivot happens to be the target, it should return it.
    Since we cannot easily control the random pivot selection without complex mocking,
    we will test a case where the pivot selection leads to this branch.
    """
    # We will use a list where the target index points to an element that is likely to be the pivot
    # or where the partition results in the pivot being the target.
    # For simplicity and determinism, we rely on the doctest logic structure.
    # Since we cannot guarantee the random pivot selection, we test a scenario where
    # the partition logic dictates the result based on the index.
    # We will test the case where the pivot is the element at the target index.
    items = [10, 20, 30, 40, 50]
    # If we search for index 2 (value 30), and the random pivot happens to be 30.
    # _partition([10, 20, 30, 40, 50], 30) -> less=[10, 20], equal=[30], greater=[40, 50]
    # m=2, count=1. index=2. m <= index < m + count (2 <= 2 < 3) is True. Should return 30.
    with patch('random.randint', return_value=2): # Mock pivot selection to be items[2] = 30
        assert quick_select(items, 2) == 30

def test_quick_select_recursive_call_to_smaller():
    """
    FIX: Test the branch where the target is in the 'smaller' partition (m > index).
    This tests the recursive call: return quick_select(smaller, index)
    """
    # We need a setup where the target index falls into the smaller partition.
    # items = [10, 20, 30, 40, 50]. Target index = 0 (value 10).
    # If pivot is 40. _partition -> less=[10, 20, 30], equal=[], greater=[50]
    # m=3, count=0. index=0. m > index (3 > 0) is True. Should recurse on smaller=[10, 20, 30] with index=0.
    items = [10, 20, 30, 40, 50]
    with patch('random.randint', return_value=3): # Mock pivot selection to be 40 (index 3)
        assert quick_select(items, 0) == 10

def test_quick_select_recursive_call_to_larger():
    """
    FIX: Test the branch where the target is in the 'larger' partition (else block).
    This tests the recursive call: return quick_select(larger, index - (m + count))
    """
    # We need a setup where the target index falls into the larger partition.
    # items = [10, 20, 30, 40, 50]. Target index = 4 (value 50).
    # If pivot is 10. _partition -> less=[], equal=[10], greater=[20, 30, 40, 50]
    # m=0, count=1. index=4. else branch: quick_select(larger, 4 - (0 + 1)) => quick_select([20, 30, 40,