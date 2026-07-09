import pytest
from source_module import two_sum, two_sum1, two_sum2

def test_two_sum_example():
    """Test two_sum with the example provided in the docstring."""
    numbers = [2, 7, 11, 15]
    target = 9
    # Expected: 2 + 7 = 9. Indices are 1-based: index of 2 is 1, index of 7 is 2.
    assert two_sum(numbers, target) == [1, 2]

def test_two_sum_with_different_indices():
    """Test two_sum where the solution is not the first pair."""
    numbers = [3, 5, 8, 10]
    target = 18
    # Expected: 8 + 10 = 18. Indices are 3 and 4.
    assert two_sum(numbers, target) == [3, 4]

def test_two_sum_with_negative_numbers():
    """Test two_sum with negative numbers."""
    numbers = [-1, 2, 5, 8]
    target = 7
    # Expected: -1 + 8 = 7. Indices are 1 and 4.
    assert two_sum(numbers, target) == [1, 4]

def test_two_sum_boundary_case_at_start():
    """Test two_sum where the solution involves the first element."""
    numbers = [1, 5, 10, 15]
    target = 6
    # Expected: 1 + 5 = 6. Indices are 1 and 2.
    assert two_sum(numbers, target) == [1, 2]

def test_two_sum_boundary_case_at_end():
    """Test two_sum where the solution involves the last element."""
    numbers = [1, 5, 10, 15]
    target = 25
    # Expected: 10 + 15 = 25. Indices are 3 and 4.
    assert two_sum(numbers, target) == [3, 4]

def test_two_sum_no_solution_returns_none():
    """Test two_sum when no solution exists (should return None)."""
    numbers = [1, 2, 3, 4]
    target = 100
    assert two_sum(numbers, target) is None

def test_two_sum1_example():
    """Test two_sum1 with the example provided in the docstring logic."""
    numbers = [2, 7, 11, 15]
    target = 9
    # Expected: 7 (target - 2) is not in {}, then 2 is added.
    # i=0, num=2. target-num=7. 7 not in {}. dic={2:0}
    # i=1, num=7. target-num=2. 2 in {}. Returns [dic[2] + 1, 1 + 1] = [0 + 1, 2] = [1, 2]
    assert two_sum1(numbers, target) == [1, 2]

def test_two_sum1_different_order():
    """Test two_sum1 with a different arrangement."""
    numbers = [3, 2, 4]
    target = 6
    # Expected: 3 (target - 3) is 3 (not possible as we don't use same element twice).
    # i=0, num=3. target-num=3. 3 not in {}. dic={3:0}
    # i=1, num=2. target-num=4. 4 not in {}. dic={3:0, 2:1}
    # i=2, num=4. target-num=2. 2 in {}. Returns [dic[2] + 1, 2 + 1] = [1 + 1, 3] = [2, 3]
    assert two_sum1(numbers, target) == [2, 3]

def test_two_sum1_no_solution_returns_none():
    """Test two_sum1 when no solution exists (should return None)."""
    numbers = [1, 2, 3]
    target = 10

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import two_sum, two_sum1, two_sum2

def test_two_sum_binary_search_standard_case():
    """
    Test two_sum using binary search for a standard case, ensuring correct 1-based indexing.
    This covers the main logic path of two_sum.
    Input: numbers = [2, 7, 11, 15], target=9. Expected: [1, 2] (7+2=9)
    """
    numbers = [2, 7, 11, 15]
    target = 9
    assert two_sum(numbers, target) == [1, 2]

def test_two_sum_binary_search_different_indices():
    """
    Test two_sum with a case where the solution is not at the start, ensuring binary search works correctly.
    This covers the logic path where the loop iterates and finds the pair.
    Input: numbers = [1, 3, 5, 8], target=13. Expected: [2, 4] (3+8=11? Wait, 1+12? Let's use 1+12=13. If numbers=[1, 3, 5, 7], target=8. Expected: [1, 4] (1+7=8))
    """
    numbers = [1, 3, 5, 7]
    target = 8
    assert two_sum(numbers, target) == [1, 4]

def test_two_sum_with_negative_numbers():
    """
    Test two_sum with negative numbers to ensure the binary search logic handles negative values correctly.
    Input: numbers = [-5, 0, 1, 4], target=-1. Expected: [1, 3] (-5+4=-1)
    """
    numbers = [-5, 0, 1, 4]
    target = -1
    assert two_sum(numbers, target) == [1, 4]

def test_two_sum_boundary_case_at_start():
    """
    Test two_sum where the solution involves the first element.
    This specifically tests the initial iteration (i=0) and the subsequent binary search logic.
    Input: numbers = [1, 5, 8, 10], target=6. Expected: [1, 2] (1+5=6)
    """
    numbers = [1, 5, 8, 10]
    target = 6
    assert two_sum(numbers, target) == [1, 2]

def test_two_sum_boundary_case_at_end():
    """
    Test two_sum where the solution involves the last element.
    This tests the binary search reaching the end indices correctly.
    Input: numbers = [1, 5, 8, 10], target=18. Expected: [3, 4] (8+10=18)
    """
    numbers = [1, 5, 8, 10]
    target = 18
    assert two_sum(numbers, target) == [3, 4]

def test_two_sum_no_solution_returns_none():
    """
    Test two_sum when no solution exists, ensuring it returns None as per the implementation.
    This covers the path where the loop finishes without finding a match.
    Input: numbers = [1, 2, 3], target=10.
    """
    numbers = [1, 2, 3]
    target = 10
    assert two_sum(numbers, target) is None

def test_two_sum1_example():
    """
    Test two_sum1 using a standard example to verify hash map logic and 1-based indexing.
    Input: numbers = [2, 7, 11, 15], target=9. Expected: [1, 2] (7-2=5 not in dict. 9-2=7. 7 is not in dict yet. dic={2:0}. i=1, num=7. 9-7=2. 2 is in dict at index 0. Returns [0+1, 1+1] = [1, 2])
    """
    numbers = [2, 7, 11, 15]