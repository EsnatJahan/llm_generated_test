from __future__ import annotations
import pytest
from source_module import find_median, interquartile_range

def test_find_median_odd_length():
    """Tests find_median with a list of odd length, based on doctest."""
    # find_median(nums=([1, 2, 2, 3, 4])) -> 2
    assert find_median([1, 2, 2, 3, 4]) == 2.0

def test_find_median_even_length():
    """Tests find_median with a list of even length, based on doctest."""
    # find_median(nums=([1, 2, 2, 3, 4, 4])) -> 2.5
    assert find_median([1, 2, 2, 3, 4, 4]) == 2.5

def test_find_median_with_negatives_and_mixed_types():
    """Tests find_median with negative numbers and mixed types, based on doctest."""
    # find_median(nums=([-1, 2, 0, 3, 4, -4])) -> 1.5
    assert find_median([-1, 2, 0, 3, 4, -4]) == 1.5

def test_find_median_with_floats():
    """Tests find_median with floating-point numbers, based on doctest."""
    # find_median(nums=([1.1, 2.2, 2, 3.3, 4.4, 4])) -> 2.65
    assert find_median([1.1, 2.2, 2, 3.3, 4.4, 4]) == 2.65

def test_find_median_single_element():
    """Tests find_median with a single element."""
    assert find_median([5]) == 5.0

def test_find_median_empty_list():
    """Tests that find_median raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="The list is empty. Provide a non-empty list."):
        find_median([])

def test_interquartile_range_basic_case():
    """Tests interquartile_range with a simple list, based on doctest."""
    # interquartile_range(nums=[4, 1, 2, 3, 2]) -> 2.0
    result = interquartile_range([4, 1, 2, 3, 2])
    assert result == 2.0

def test_interquartile_range_large_list_case():
    """Tests interquartile_range with a larger list, based on doctest."""
    # interquartile_range(nums = [-2, -7, -10, 9, 8, 4, -67, 45]) -> 17.0
    result = interquartile_range([-2, -7, -10, 9, 8, 4, -67, 45])
    assert result == 17.0

def test_interquartile_range_float_case():
    """Tests interquartile_range with floating-point numbers, based on doctest."""
    # interquartile_range(nums = [-2.1, -7.1, -10.1, 9.1, 8.1, 4.1, -67.1, 45.1]) -> 17.2
    result = interquartile_range([-2.1, -7.1, -10.1, 9.1, 8.1, 4.1, -67.1, 45.1])
    assert result == 17.2

def test_interquartile_range_all_zeros():
    """Tests interquartile_range when all elements are zero, based on doctest."""
    # interquartile_range(nums = [0, 0, 0, 0, 0]) -> 0.0
    assert interquartile_range([0, 0, 0, 0, 0]) == 0.0

def test_interquartile_range_empty_list():
    """Tests that interquartile_range raises ValueError for an empty list, based on doctest."""

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import find_median, interquartile_range

def test_find_median_empty_list():
    """
    FIX: Test the behavior of find_median with an empty list.
    Based on the source code, this should raise an IndexError because len(nums) is 0,
    and accessing nums[div] or nums[(div) - 1] will fail if not handled.
    However, the provided source code does not explicitly handle empty lists for find_median,
    it relies on len(nums) >= 1 for the logic to proceed safely.
    We test for the expected failure mode based on the implementation.
    """
    with pytest.raises(IndexError):
        find_median([])

def test_interquartile_range_empty_list_raises_value_error():
    """
    FIX: Test the explicit error handling for an empty list in interquartile_range.
    The doctest shows a ValueError is raised.
    """
    with pytest.raises(ValueError, match="The list is empty. Provide a non-empty list."):
        interquartile_range([])

def test_interquartile_range_odd_length_data():
    """
    Test case for interquartile_range with an odd number of elements to ensure Q1 and Q3 calculation is correct.
    We use a simple set of numbers where the median calculation is straightforward.
    Input: [1, 2, 3, 4, 5]. Sorted: [1, 2, 3, 4, 5]. Length=5. div=2, mod=1.
    Q1 = find_median(nums[:2]) = find_median([1, 2]) = (1+2)/2 = 1.5
    Q3 = find_median(nums[2:5]) = find_median([3, 4, 5]) = 4
    IQR = 4 - 1.5 = 2.5
    """
    nums = [1, 2, 3, 4, 5]
    # Expected calculation:
    # Sorted: [1, 2, 3, 4, 5]. Length=5. div=2, mod=1.
    # Q1 = find_median([1, 2]) = (1+2)/2 = 1.5
    # half_length = 1.
    # Q3 = find_median([3, 4, 5]) = 4
    # IQR = 4 - 1.5 = 2.5
    assert interquartile_range(nums) == 2.5

def test_interquartile_range_even_length_data():
    """
    Test case for interquartile_range with an even number of elements.
    We use the doctest example: [4, 1, 2, 3, 2] -> Sorted: [1, 2, 2, 3, 4]. Length=5. Wait, the doctest has 5 elements.
    Let's test an even length case. Input: [1, 2, 3, 4]. Length=4. div=2, mod=0.
    Q1 = find_median(nums[:2]) = find_median([1, 2]) = 1.5
    half_length = 2.
    Q3 = find_median(nums[2:4]) = find_median([3, 4]) = 3.5
    IQR = 3.5 - 1.5 = 2.0
    """
    nums = [1, 2, 3, 4]
    # Expected calculation:
    # Sorted: [1, 2, 3, 4]. Length=4. div=2, mod=0.
    # Q1 = find_median([1, 2]) = (1+2)/2 = 1.5
    # half_length = 2.
    # Q3 = find_median([3, 4]) = (3+4)/2 = 3.5
    # IQR = 3.5 - 1.5 = 2.0
    assert interquartile_range(nums) == 2.0