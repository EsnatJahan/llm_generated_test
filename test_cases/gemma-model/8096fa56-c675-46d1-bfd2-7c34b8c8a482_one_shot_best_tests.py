import pytest
from source_module import PrefixSum

def test_prefix_sum_initialization_non_empty():
    """Test initialization of PrefixSum with a non-empty array."""
    array = [1, 2, 3, 4]
    ps = PrefixSum(array)
    # Expected prefix sums: [1, 3, 6, 10]
    assert ps.prefix_sum == [1, 3, 6, 10]

def test_prefix_sum_initialization_empty_array():
    """Test initialization of PrefixSum with an empty array."""
    array = []
    ps = PrefixSum(array)
    # Expected prefix sum list should be empty
    assert ps.prefix_sum == []

def test_get_sum_normal_case_full_range():
    """Test get_sum for the entire range [0, end]."""
    ps = PrefixSum([1, 2, 3])
    # Expected: sum([1, 2, 3]) = 6
    assert ps.get_sum(0, 2) == 6

def test_get_sum_normal_case_partial_range():
    """Test get_sum for a partial range [start, end] where start > 0."""
    ps = PrefixSum([1, 2, 3])
    # Expected: sum([2, 3]) = 5 (prefix_sum[2] - prefix_sum[1-1] = 6 - 1 = 5)
    assert ps.get_sum(1, 2) == 5

def test_get_sum_single_element_range():
    """Test get_sum for a range containing only one element [i, i]."""
    ps = PrefixSum([1, 2, 3])
    # Expected: sum([3]) = 3 (prefix_sum[2] - prefix_sum[1] = 6 - 3 = 3)
    assert ps.get_sum(2, 2) == 3

def test_get_sum_single_element_at_start():
    """Test get_sum for a range starting at 0, single element."""
    ps = PrefixSum([1, 2, 3])
    # Expected: sum([1]) = 1 (prefix_sum[0] = 1)
    assert ps.get_sum(0, 0) == 1

def test_get_sum_with_negative_numbers():
    """Test get_sum with an array containing negative numbers."""
    array = [1, -2, 3]
    ps = PrefixSum(array)
    # Prefix sums: [1, -1, 2]
    # get_sum(0, 2) -> 2
    assert ps.get_sum(0, 2) == 2
    # get_sum(1, 2) -> sum([-2, 3]) = 1 (prefix_sum[2] - prefix_sum[0] = 2 - 1 = 1)
    assert ps.get_sum(1, 2) == 1

def test_get_sum_edge_case_empty_array():
    """Test get_sum raises ValueError when PrefixSum is initialized with an empty array."""
    ps = PrefixSum([])
    with pytest.raises(ValueError, match="The array is empty."):
        ps.get_sum(0, 0)

def test_get_sum_edge_case_invalid_start_negative():
    """Test get_sum raises ValueError for negative start index."""
    ps = PrefixSum([1, 2, 3])
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(-1, 2)

def test_get_sum_edge_case_invalid_end_out_of_bounds():
    """Test get_sum raises ValueError for end index out of bounds."""
    ps = PrefixSum([1, 2, 3]) # Length is 3, valid indices 0, 1, 2
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(0, 3) # Index 3 is out of bounds

def test_get_sum_edge_case_start_greater_than_end():
    """Test get_sum raises ValueError when start index is greater than end index."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import PrefixSum

def test_get_sum_empty_array_raises_value_error():
    """
    FIX: Test the specific case where PrefixSum is initialized with an empty array
    and get_sum is called. This covers the first check in get_sum.
    """
    with pytest.raises(ValueError, match="The array is empty."):
        PrefixSum([]).get_sum(0, 0)

def test_get_sum_invalid_range_start_negative():
    """
    FIX: Test the branch in get_sum where start < 0, which should raise ValueError.
    """
    ps = PrefixSum([1, 2, 3])
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(-1, 2)

def test_get_sum_invalid_range_end_out_of_bounds():
    """
    FIX: Test the branch in get_sum where end >= len(self.prefix_sum), which should raise ValueError.
    """
    ps = PrefixSum([1, 2, 3])  # Length is 3, valid indices are 0, 1, 2
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(0, 3)

def test_get_sum_invalid_range_start_greater_than_end():
    """
    FIX: Test the branch in get_sum where start > end, which should raise ValueError.
    """
    ps = PrefixSum([1, 2, 3])
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(2, 1)

def test_get_sum_start_is_zero_full_range():
    """
    FIX: Test the specific branch in get_sum where start == 0, checking the full range sum.
    (Covers line 73)
    """
    ps = PrefixSum([1, 2, 3])
    # Expected: prefix_sum[2] = 6
    assert ps.get_sum(0, 2) == 6

def test_get_sum_partial_range_standard():
    """
    FIX: Test a standard partial range sum (start > 0).
    (Covers line 83/84 logic path)
    """
    ps = PrefixSum([1, 2, 3])
    # get_sum(1, 2) -> prefix_sum[2] - prefix_sum[0] = 6 - 1 = 5
    assert ps.get_sum(1, 2) == 5

def test_get_sum_single_element_at_start():
    """
    FIX: Test the case where start == end (start > 0).
    (Covers line 83/84 logic path)
    """
    ps = PrefixSum([1, 2, 3])
    # get_sum(2, 2) -> prefix_sum[2] - prefix_sum[1] = 6 - 2 = 4 (Wait, doc says 3. Let's re-check prefix sums)
    # Prefix sums: [1, 3, 6]
    # get_sum(2, 2): start=2, end=2. prefix_sum[2] - prefix_sum[1] = 6 - 3 = 3. Correct.
    assert ps.get_sum(2, 2) == 3

def test_get_sum_with_negative_numbers():
    """
    FIX: Test get_sum functionality with negative numbers to ensure prefix sum logic holds.
    """
    ps = PrefixSum([1, -2, 3])
    # Prefix sums: [1, -1, 2]
    # Test case from docs: contains_sum(2) is True.
    # Test get_sum(0, 2) -> 2
    assert ps.get_sum(0, 2) == 2

def test_contains_sum_target_present():
    """
    FIX: Test contains_sum where the target sum is present (positive case).
    (Covers the logic path for finding sum_item - target_sum in sums)
    """
    ps = PrefixSum([1, 2, 3])
    # Target 5. Prefix