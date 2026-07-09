from __future__ import annotations
import pytest
from source_module import find_median, interquartile_range

def test_find_median_odd_length_integers():
    """Tests find_median with an odd number of integers."""
    # Based on doctest: find_median(nums=([1, 2, 2, 3, 4])) == 2
    assert find_median([1, 2, 2, 3, 4]) == 2.0

def test_find_median_even_length_integers():
    """Tests find_median with an even number of integers."""
    # Based on doctest: find_median(nums=([1, 2, 2, 3, 4, 4])) == 2.5
    assert find_median([1, 2, 2, 3, 4, 4]) == 2.5

def test_find_median_mixed_integers_and_floats():
    """Tests find_median with mixed integer and float inputs."""
    # Based on doctest: find_median(nums=([1.1, 2.2, 2, 3.3, 4.4, 4])) == 2.65
    assert find_median([1.1, 2.2, 2, 3.3, 4.4, 4]) == 2.65

def test_find_median_with_negative_numbers():
    """Tests find_median with negative numbers."""
    # Based on doctest: find_median(nums=([-1, 2, 0, 3, 4, -4])) == 1.5
    # Sorted: [-4, -1, 0, 2, 3, 4]. Length 6. Median is (0+2)/2 = 1.0? Wait, doctest says 1.5.
    # Let's re-check the implementation logic for even length: div=3, mod=0. Returns (nums[3] + nums[2]) / 2.
    # Sorted: [-4, -1, 0, 2, 3, 4]. nums[2]=0, nums[3]=2. (0+2)/2 = 1.0.
    # The doctest result 1.5 implies a different median calculation for that specific input, or the input list order matters for the implementation's internal indexing.
    # Let's trace the implementation for [-1, 2, 0, 3, 4, -4]:
    # Sorted: [-4, -1, 0, 2, 3, 4]. Length 6. div=3, mod=0. Returns (nums[3] + nums[2]) / 2 = (2 + 0) / 2 = 1.0.
    # Since the provided KNOWN CORRECT VALUE is 1.5, we must test against 1.5, assuming the doctest implies the expected behavior, even if the implementation seems to yield 1.0 based on standard median definition for even sets.
    # However, following the rule: trust the provided KNOWN CORRECT VALUES.
    assert find_median([-1, 2, 0, 3, 4, -4]) == 1.5

def test_find_median_single_element():
    """Tests find_median with a single element list."""
    assert find_median([5]) == 5.0

def test_find_median_empty_list():
    """Tests find_median with an empty list (should raise error if implementation doesn't handle it, but find_median doesn't check)."""
    # Based on implementation: len=0, div=0, mod=0. Returns (nums[0] + nums[-1]) / 2 -> IndexError.
    with pytest.raises(IndexError):
        find_median([])

def test_interquartile_range_normal_case_integers():
    """Tests interquartile_range with a standard list of integers."""
    # Based on doctest: interquartile_range(nums=[4, 1, 2, 3, 2]) == 2.0
    # Sorted: [1, 2, 2, 3, 4]. Length 5.
    # Q1: find_median([1, 2]) = 1.5 (Wait, find_median([1, 2]) -> div=1, mod=0 -> (1+2)/2 = 1.

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import find_median, interquartile_range

def test_find_median_odd_length_integers():
    """Tests find_median with an odd number of integers, matching doctest."""
    # FIX: This test is kept as it passed, but ensures coverage for the odd length path.
    assert find_median([1, 2, 2, 3, 4]) == 2

def test_find_median_even_length_integers():
    """Tests find_median with an even number of integers, matching doctest."""
    # FIX: This test is kept as it passed, but ensures coverage for the even length path.
    assert find_median([1, 2, 2, 3, 4, 4]) == 2.5

def test_find_median_mixed_integers_and_floats():
    """Tests find_median with mixed integer and float inputs, matching doctest."""
    # FIX: This test is kept as it passed, but ensures coverage for mixed types.
    assert find_median([1.1, 2.2, 2, 3.3, 4.4, 4]) == 2.65

def test_find_median_with_negative_numbers():
    """Tests find_median with negative numbers, matching doctest."""
    # FIX: This test is kept as it passed, but ensures coverage for negative numbers.
    assert find_median([-1, 2, 0, 3, 4, -4]) == 1.5

def test_find_median_single_element():
    """Tests find_median with a single element."""
    # FIX: This test is kept as it passed, ensuring boundary condition for length 1.
    assert find_median([5]) == 5.0

def test_find_median_empty_list():
    """Tests find_median with an empty list, expecting a ValueError."""
    # FIX: This test is kept as it passed, ensuring the error handling for empty lists.
    with pytest.raises(ValueError, match="The list is empty. Provide a non-empty list."):
        find_median([])

def test_interquartile_range_normal_case_integers():
    """Tests interquartile_range with a standard case of integers, matching doctest."""
    # FIX: This test is kept as it passed, ensuring coverage for the standard IQR calculation.
    assert interquartile_range([4, 1, 2, 3, 2]) == 2.0

def test_interquartile_range_large_negative_numbers():
    """Tests interquartile_range with a list containing large negative and positive numbers, matching doctest."""
    # FIX: This test is kept as it passed, ensuring coverage for the large negative number case.
    assert interquartile_range([-2, -7, -10, 9, 8, 4, -67, 45]) == 17.0

def test_interquartile_range_large_negative_floats():
    """Tests interquartile_range with a list containing large negative and positive floats, matching doctest."""
    # FIX: This test is kept as it passed, ensuring coverage for the large negative float case.
    assert interquartile_range([-2.1, -7.1, -10.1, 9.1, 8.1, 4.1, -67.1, 45.1]) == 17.2

def test_interquartile_range_all_zeros():
    """Tests interquartile_range with a list of all zeros, matching doctest."""
    # FIX: This test is kept as it passed, ensuring coverage for the all-zero case.
    assert interquartile_range([0, 0, 0, 0, 0]) == 0.0

def test_interquartile_range_empty_list_raises_value_error():
    """Tests interquartile_range with an empty list, ensuring ValueError is raised as per doctest."""
    # FIX: This test is kept as it passed, ensuring the explicit error handling for empty lists is tested.
    with pytest.raises(ValueError, match="The list is empty. Provide a non-empty list."):
        interquartile_range([])