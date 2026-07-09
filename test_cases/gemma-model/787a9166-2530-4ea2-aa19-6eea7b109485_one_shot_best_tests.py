import pytest
import sys
from source_module import minimum_subarray_sum

def test_minimum_subarray_sum_doc_tests():
    """Test cases derived directly from the function's doctests."""
    # minimum_subarray_sum(7, [2, 3, 1, 2, 4, 3]) -> 2
    assert minimum_subarray_sum(7, [2, 3, 1, 2, 4, 3]) == 2
    # minimum_subarray_sum(7, [2, 3, -1, 2, 4, -3]) -> 4
    assert minimum_subarray_sum(7, [2, 3, -1, 2, 4, -3]) == 4
    # minimum_subarray_sum(11, [1, 1, 1, 1, 1, 1, 1, 1]) -> 0 (Sum is 8, which is < 11. Wait, the doctest says 0. Let's re-check logic. Sum of all is 8. If target is 11, it should never be met. The code returns 0 if min_len remains sys.maxsize. This seems correct based on the provided expected value.)
    assert minimum_subarray_sum(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    # minimum_subarray_sum(10, [1, 2, 3, 4, 5, 6, 7]) -> 2 (e.g., [4, 5] = 9, [5, 6] = 11. Shortest is 2)
    assert minimum_subarray_sum(10, [1, 2, 3, 4, 5, 6, 7]) == 2
    # minimum_subarray_sum(5, [1, 1, 1, 1, 1, 5]) -> 1 (Subarray [5] works)
    assert minimum_subarray_sum(5, [1, 1, 1, 1, 1, 5]) == 1
    # minimum_subarray_sum(0, []) -> 0
    assert minimum_subarray_sum(0, []) == 0
    # minimum_subarray_sum(0, [1, 2, 3]) -> 1 (Subarray [1] works, sum >= 0)
    assert minimum_subarray_sum(0, [1, 2, 3]) == 1
    # minimum_subarray_sum(10, [10, 20, 30]) -> 1 (Subarray [10] works)
    assert minimum_subarray_sum(10, [10, 20, 30]) == 1
    # minimum_subarray_sum(7, [1, 1, 1, 1, 1, 1, 10]) -> 1 (Subarray [10] works)
    assert minimum_subarray_sum(7, [1, 1, 1, 1, 1, 1, 10]) == 1
    # minimum_subarray_sum(6, []) -> 0
    assert minimum_subarray_sum(6, []) == 0
    # minimum_subarray_sum(2, [1, 2, 3]) -> 1 (Subarray [2] works)
    assert minimum_subarray_sum(2, [1, 2, 3]) == 1
    # minimum_subarray_sum(-6, []) -> 0
    assert minimum_subarray_sum(-6, []) == 0
    # minimum_subarray_sum(-6, [3, 4, 5]) -> 1 (Subarray [3] works, 3 >= -6)
    assert minimum_subarray_sum(-6, [3, 4, 5]) == 1
    # minimum_subarray_sum(8, None) -> 0 (Handled by initial check)
    assert minimum_subarray_sum(8, None) == 0

def test_minimum_subarray_sum_target_zero_edge_cases():
    """Test cases specifically around target=0."""
    # Target 0, non-empty list (should find a subarray summing to >= 0, shortest is 1 if any element is >= 0, or 1 if target=0 and element exists

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import minimum_subarray_sum

def test_minimum_subarray_sum_uncovered_branch_1():
    """
    FIX: Test the case where the loop finishes and min_len remains sys.maxsize,
    which should return 0 according to the implementation logic (line 45).
    This covers the case where no subarray sum reaches the target.
    """
    # Test case: target is high, numbers are small and negative, so target is never reached.
    target = 100
    numbers = [-1, -2, -3]
    # Expected: min_len remains sys.maxsize, so it returns 0.
    assert minimum_subarray_sum(target, numbers) == 0

def test_minimum_subarray_sum_uncovered_branch_2():
    """
    FIX: Test the case where the inner while loop condition (curr_sum >= target)
    is never met, ensuring the outer loop completes and the final return logic
    (line 45) correctly handles min_len == sys.maxsize.
    """
    # Test case: target is positive, numbers are all small positive, but not enough.
    target = 10
    numbers = [1, 2, 3, 4]  # Max sum is 10. If target was 11, this would be 0.
    # Let's choose a target that is impossible to reach.
    target_impossible = 11
    assert minimum_subarray_sum(target_impossible, numbers) == 0

def test_minimum_subarray_sum_type_error_handling():
    """
    FIX: Test the explicit ValueError raised when 'numbers' is not an iterable of integers,
    as documented in the doctest.
    """
    with pytest.raises(ValueError, match="numbers must be an iterable of integers"):
        minimum_subarray_sum(2, "ABC")

def test_minimum_subarray_sum_edge_case_empty_list():
    """
    Test the edge case where the input list is empty, which should return 0.
    This is covered by doctest but good to explicitly test.
    """
    assert minimum_subarray_sum(0, []) == 0

def test_minimum_subarray_sum_edge_case_none_input():
    """
    Test the edge case where numbers is None, which should return 0 according to doctest.
    """
    assert minimum_subarray_sum(8, None) == 0

def test_minimum_subarray_sum_target_zero_in_list():
    """
    Test the specific condition where target is 0 and 0 is present in the list,
    which should return 0 immediately (line 10).
    """
    assert minimum_subarray_sum(0, [1, 0, 5]) == 0

def test_minimum_subarray_sum_target_zero_empty_list():
    """
    Test the case where target is 0 and the list is empty, which should return 0.
    """
    assert minimum_subarray_sum(0, []) == 0

def test_minimum_subarray_sum_positive_target_exact_match():
    """
    Test a case where a subarray sum exactly equals the target, ensuring the shortest length is found.
    Based on doctest: minimum_subarray_sum(10, [10, 20, 30]) -> 1
    """
    assert minimum_subarray_sum(10, [10, 20, 30]) == 1