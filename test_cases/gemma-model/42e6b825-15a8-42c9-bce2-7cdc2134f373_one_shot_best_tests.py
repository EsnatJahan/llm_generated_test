import pytest
from source_module import single_number3

def test_single_number3_example_case():
    """
    Tests the function with the example provided in the docstring:
    nums = [1, 2, 1, 3, 2, 5], expected result is [3, 5] (order doesn't matter).
    """
    nums = [1, 2, 1, 3, 2, 5]
    result = single_number3(nums)
    # Check if the returned list contains the expected elements, regardless of order
    assert set(result) == {3, 5}

def test_single_number3_simple_case():
    """
    Tests a simple case where the two single numbers are small.
    nums = [1, 2, 3, 2, 1] -> single numbers are 3 and (something else, wait, this violates the premise)
    Let's construct a valid case: pairs are (1, 1), (2, 2). Singles are 3, 4.
    nums = [1, 1, 2, 2, 3, 4]
    """
    nums = [1, 1, 2, 2, 3, 4]
    result = single_number3(nums)
    assert set(result) == {3, 4}

def test_single_number3_larger_numbers():
    """
    Tests with larger integer values.
    Pairs: (10, 10), (20, 20). Singles: 100, 200.
    nums = [10, 10, 20, 20, 100, 200]
    """
    nums = [10, 10, 20, 20, 100, 200]
    result = single_number3(nums)
    assert set(result) == {100, 200}

def test_single_number3_negative_numbers():
    """
    Tests with negative numbers.
    Pairs: (-5, -5), (1, 1). Singles: -10, 2.
    nums = [-5, -5, 1, 1, -10, 2]
    """
    nums = [-5, -5, 1, 1, -10, 2]
    result = single_number3(nums)
    assert set(result) == {-10, 2}

def test_single_number3_single_number_is_large():
    """
    Tests a case where one single number is significantly larger than the pairs.
    Pairs: (1, 1). Singles: 1000, 2.
    nums = [1, 1, 1000, 2]
    """
    nums = [1, 1, 1000, 2]
    result = single_number3(nums)
    assert set(result) == {1000, 2}

def test_single_number3_boundary_case_small_numbers():
    """
    Tests the smallest possible valid input size (N=4, 2 pairs, 2 singles).
    Pairs: (0, 0), (1, 1). Singles: 2, 3.
    nums = [0, 0, 1, 1, 2, 3]
    """
    nums = [0, 0, 1, 1, 2, 3]
    result = single_number3(nums)
    assert set(result) == {2, 3}

def test_single_number3_all_numbers_are_zero_except_singles():
    """
    Tests a case where all paired numbers are 0.
    Pairs: (0, 0), (0, 0). Singles: 5, 10.
    nums = [0, 0, 0, 0, 5, 10]
    """
    nums = [0, 0, 0, 0, 5, 10]
    result = single_number3(nums)
    assert set(result) == {5, 10}