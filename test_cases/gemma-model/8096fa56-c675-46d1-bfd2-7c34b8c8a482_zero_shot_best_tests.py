import pytest
from source_module import PrefixSum

def test_prefix_sum_initialization_non_empty():
    """Test initialization of PrefixSum with a non-empty array."""
    array = [1, 2, 3, 4]
    ps = PrefixSum(array)
    # Expected prefix sums: [1, 3, 6, 10]
    assert ps.prefix_sum == [1, 3, 6, 10]

def test_prefix_sum_initialization_empty():
    """Test initialization of PrefixSum with an empty array."""
    array = []
    ps = PrefixSum(array)
    # Expected prefix sum list should be empty
    assert ps.prefix_sum == []

def test_get_sum_normal_case_full_range():
    """Test get_sum for the entire range [0, len-1]."""
    array = [1, 2, 3]
    ps = PrefixSum(array)
    # Prefix sums: [1, 3, 6]
    # get_sum(0, 2) should be 6
    assert ps.get_sum(0, 2) == 6

def test_get_sum_normal_case_middle_range():
    """Test get_sum for a middle range [start, end]."""
    array = [1, 2, 3]
    ps = PrefixSum(array)
    # Prefix sums: [1, 3, 6]
    # get_sum(1, 2) = prefix_sum[2] - prefix_sum[1-1] = 6 - 1 = 5
    assert ps.get_sum(1, 2) == 5

def test_get_sum_normal_case_single_element():
    """Test get_sum for a single element range [i, i]."""
    array = [1, 2, 3]
    ps = PrefixSum(array)
    # get_sum(2, 2) = prefix_sum[2] - prefix_sum[2-1] = 6 - 3 = 3
    assert ps.get_sum(2, 2) == 3

def test_get_sum_edge_case_start_zero():
    """Test get_sum when start index is 0."""
    array = [10, 20, 30]
    ps = PrefixSum(array)
    # get_sum(0, 1) should be prefix_sum[1] = 30
    assert ps.get_sum(0, 1) == 30

def test_get_sum_edge_case_single_element_start_zero():
    """Test get_sum for a single element starting at 0."""
    array = [5]
    ps = PrefixSum(array)
    assert ps.get_sum(0, 0) == 5

def test_get_sum_error_empty_array():
    """Test get_sum raises ValueError when the PrefixSum object is initialized with an empty array."""
    ps = PrefixSum([])
    with pytest.raises(ValueError, match="The array is empty."):
        ps.get_sum(0, 0)

def test_get_sum_error_start_negative():
    """Test get_sum raises ValueError when start index is negative."""
    array = [1, 2, 3]
    ps = PrefixSum(array)
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(-1, 2)

def test_get_sum_error_end_out_of_bounds():
    """Test get_sum raises ValueError when end index is out of bounds (too large)."""
    array = [1, 2, 3] # Length is 3, valid indices 0, 1, 2
    ps = PrefixSum(array)
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(0, 3)

def test_get_sum_error_start_greater_than_end():
    """Test get_sum raises ValueError when start index is greater than end index."""
    array = [1, 2, 3]
    ps = PrefixSum(array)
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(2, 1)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import PrefixSum

def test_get_sum_empty_array():
    """
    FIX: Test the specific case where PrefixSum is initialized with an empty array,
    which should raise a ValueError as per doctest.
    """
    with pytest.raises(ValueError, match="The array is empty."):
        PrefixSum([]).get_sum(0, 0)

def test_get_sum_invalid_range_negative_start():
    """
    FIX: Test the boundary condition for get_sum where start is negative,
    which should raise a ValueError as per doctest.
    """
    ps = PrefixSum([1, 2, 3])
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(-1, 2)

def test_get_sum_invalid_range_end_out_of_bounds():
    """
    FIX: Test the boundary condition for get_sum where end is out of bounds,
    which should raise a ValueError as per doctest.
    """
    ps = PrefixSum([1, 2, 3])
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(0, 3) # Index 3 is out of bounds for length 3 array (indices 0, 1, 2)

def test_get_sum_invalid_range_start_greater_than_end():
    """
    FIX: Test the boundary condition for get_sum where start > end,
    which should raise a ValueError as per doctest.
    """
    ps = PrefixSum([1, 2, 3])
    with pytest.raises(ValueError, match="Invalid range specified."):
        ps.get_sum(2, 1)

def test_get_sum_boundary_case_start_zero():
    """
    This test covers the branch where start == 0, ensuring it returns prefix_sum[end].
    This is a specific path covered by the logic: if start == 0: return self.prefix_sum[end]
    """
    ps = PrefixSum([1, 2, 3])
    # Expected: prefix_sum[2] = 6
    assert ps.get_sum(0, 2) == 6

def test_get_sum_boundary_case_single_element_start_zero():
    """
    This test covers the specific case from the doctest: PrefixSum([]).get_sum(0, 0)
    (Although this raises an error, we test the successful path for a single element array).
    Test case: PrefixSum([5]).get_sum(0, 0) should return 5.
    """
    ps = PrefixSum([5])
    assert ps.get_sum(0, 0) == 5

def test_get_sum_edge_case_single_element_start_zero():
    """
    This test covers the specific case from the doctest: PrefixSum([1,2,3]).get_sum(2, 2)
    (start=2, end=2). This tests the final return path when start != 0.
    Expected: prefix_sum[2] - prefix_sum[1] = 3 - 2 = 1. Wait, the doc says 3.
    Let's re-check prefix sums for [1, 2, 3]: prefix_sum = [1, 3, 6].
    get_sum(2, 2): start=2, end=2. start != 0. Return prefix_sum[2] - prefix_sum[1] = 6 - 3 = 3. Correct.
    """
    ps = PrefixSum([1, 2, 3])
    assert ps.get_sum(2, 2) == 3

def test_get_sum_middle_range_case():
    """
    This test covers the case where start > 0 and start < end, testing the main subtraction logic.
    Test case: PrefixSum([1,2,3]).get_sum(1, 2)
    Expected: prefix_sum[2] - prefix_sum[0] = 6 - 1 = 5.
    """
    ps = PrefixSum([1, 2, 3])
    assert ps.get_sum(1, 2) == 5