import pytest
from source_module import _partition, quick_select, median

def test_partition_basic_case():
    """Test _partition with a simple list and a pivot."""
    data = [1, 5, 2, 8, 3]
    pivot = 3
    # Expected: less=[1, 2], equal=[3], greater=[5, 8] (order within lists depends on implementation, but content must match)
    less, equal, greater = _partition(data, pivot)
    
    assert set(less) == {1, 2}
    assert set(equal) == {3}
    assert set(greater) == {5, 8}
    assert len(less) + len(equal) + len(greater) == len(data)

def test_partition_all_equal():
    """Test _partition when all elements are equal to the pivot."""
    data = [5, 5, 5, 5]
    pivot = 5
    less, equal, greater = _partition(data, pivot)
    
    assert len(less) == 0
    assert len(equal) == 4
    assert len(greater) == 0
    assert equal == [5, 5, 5, 5]

def test_partition_no_elements_less_than_pivot():
    """Test _partition when all elements are greater than the pivot."""
    data = [10, 20, 30]
    pivot = 5
    less, equal, greater = _partition(data, pivot)
    
    assert len(less) == 0
    assert len(equal) == 0
    assert set(greater) == {10, 20, 30}

def test_partition_no_elements_greater_than_pivot():
    """Test _partition when all elements are less than or equal to the pivot."""
    data = [1, 2, 3]
    pivot = 5
    less, equal, greater = _partition(data, pivot)
    
    assert set(less) == {1, 2, 3}
    assert len(equal) == 0
    assert len(greater) == 0

def test_quick_select_doc_test_1():
    """Test quick_select based on the first doctest example."""
    items = [2, 4, 5, 7, 899, 54, 32]
    index = 5
    expected = 54
    # Note: Since quick_select uses random pivot selection, we cannot guarantee the exact path,
    # but we test against the documented expected result.
    assert quick_select(items, index) == expected

def test_quick_select_doc_test_2():
    """Test quick_select based on the second doctest example."""
    items = [2, 4, 5, 7, 899, 54, 32]
    index = 1
    expected = 4
    assert quick_select(items, index) == expected

def test_quick_select_doc_test_3():
    """Test quick_select based on the third doctest example."""
    items = [5, 4, 3, 2]
    index = 2
    expected = 4
    assert quick_select(items, index) == expected

def test_quick_select_doc_test_4():
    """Test quick_select based on the fourth doctest example."""
    items = [3, 5, 7, 10, 2, 12]
    index = 3
    expected = 7
    assert quick_select(items, index) == expected

def test_quick_select_invalid_index_too_large():
    """Test quick_select returns None when index is out of bounds (too large)."""
    items = [1, 2, 3]
    index = 3
    assert quick_select(items, index) is None

def test_quick_select_invalid_index_negative():
    """Test quick_select returns None when index is negative."""
    items = [1, 2, 3]
    index = -1
    assert quick_select(items, index) is None

def test_quick_select_edge_case_index_at_start():
    """Test quick_select when index is 0."""
    # Using a simple list

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import Mock
import pytest
from unittest.mock import patch
from source_module import quick_select, median, _partition

def test_quick_select_edge_case_index_out_of_bounds():
    """
    FIX: Test the invalid input handling for quick_select when index is out of bounds
    (index >= len(items) or index < 0). Expected return is None.
    """
    items = [1, 2, 3]
    assert quick_select(items, 3) is None
    assert quick_select(items, -1) is None

def test_quick_select_path_pivot_is_equal_to_target():
    """
    FIX: Test the branch where the pivot value itself is the element we are looking for.
    This should hit the condition: m <= index < m + count.
    We need to mock random.randint to ensure a predictable pivot selection.
    """
    items = [10, 20, 30]
    target_index = 1  # We expect 20 if 20 is chosen as pivot, or if the partition places it correctly.
    
    # Mock random.randint to always pick the middle element (20) as pivot for deterministic testing
    with patch('random.randint', return_value=1):
        # If pivot is 20: less=[], equal=[20], greater=[30]
        # m=0, count=1. index=1. Condition: 0 <= 1 < 0 + 1 (True). Should return pivot (20).
        result = quick_select(items, target_index)
        assert result == 20

def test_quick_select_path_must_be_in_smaller():
    """
    FIX: Test the branch where the target index falls within the 'smaller' partition range.
    This tests the recursive call: elif m > index: return quick_select(smaller, index)
    """
    items = [10, 20, 30, 40, 50]
    # If we target index 0, and the pivot is 30 (index 2).
    # Partition: less=[10, 20], equal=[30], greater=[40, 50]
    # m=2, count=1. index=0. Condition: m > index (2 > 0) is True. Recurse on smaller.
    # We expect quick_select([10, 20], 0) to return 10.
    
    # Mock random.randint to pick 30 (index 2) as pivot
    with patch('random.randint', return_value=2):
        result = quick_select(items, 0)
        assert result == 10

def test_quick_select_path_must_be_in_larger():
    """
    FIX: Test the branch where the target index falls within the 'larger' partition range.
    This tests the recursive call: else: return quick_select(larger, index - (m + count))
    """
    items = [10, 20, 30, 40, 50]
    # If we target index 4, and the pivot is 30 (index 2).
    # Partition: less=[10, 20], equal=[30], greater=[40, 50]
    # m=2, count=1. index=4. Condition: m <= index < m + count (2 <= 4 < 3) is False.
    # Condition: m > index (2 > 4) is False.
    # Must be in larger: index - (m + count) = 4 - (2 + 1) = 1. Recurse on larger with index 1.
    # We expect quick_select([40, 50], 1) to return 50 (since index 1 in [40, 50] is 50).
    
    # Mock random.randint to pick 30 (index 2) as pivot
    with patch('random.randint', return_value=2):
        result = quick_select(items, 4)
        assert result == 50