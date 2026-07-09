import pytest
from source_module import single_number3

def test_example_case():
    """
    Tests the example case provided in the docstring: nums = [1, 2, 1, 3, 2, 5] should return [3, 5] (order agnostic).
    """
    nums = [1, 2, 1, 3, 2, 5]
    result = single_number3(nums)
    # Since order is not important, we check if the returned set matches the expected set {3, 5}
    assert set(result) == {3, 5}

def test_simple_case_small_numbers():
    """
    Tests a simple case with small positive integers.
    nums = [1, 2, 1, 3, 2] -> Expected single numbers are 3 and (the remaining single number, which is 5 if we assume the structure implies 5 is present, but based on the rule, one number must be missing from the example structure if we only use these).
    Let's construct a valid input: pairs are (1, 1), (2, 2). Singles are 3 and 4.
    nums = [1, 2, 1, 2, 3, 4]
    """
    nums = [1, 2, 1, 2, 3, 4]
    result = single_number3(nums)
    assert set(result) == {3, 4}

def test_case_with_negative_numbers():
    """
    Tests a case involving negative numbers.
    Pairs: (-5, -5), (10, 10). Singles: -1, 20.
    nums = [-5, 10, -5, 10, -1, 20]
    """
    nums = [-5, 10, -5, 10, -1, 20]
    result = single_number3(nums)
    assert set(result) == {-1, 20}

def test_case_with_zero():
    """
    Tests a case including zero.
    Pairs: (0, 0), (5, 5). Singles: 1, 2.
    nums = [0, 5, 5, 1, 2]
    """
    nums = [0, 5, 5, 1, 2]
    result = single_number3(nums)
    assert set(result) == {1, 2}

def test_case_with_large_numbers():
    """
    Tests a case with larger numbers to ensure XOR operations handle them correctly.
    Pairs: (1000, 1000), (2000, 2000). Singles: 10000, 20000.
    nums = [1000, 2000, 1000, 2000, 10000, 20000]
    """
    nums = [1000, 2000, 1000, 2000, 10000, 20000]
    result = single_number3(nums)
    assert set(result) == {10000, 20000}

def test_case_where_single_numbers_are_large_and_small():
    """
    Tests a case where one single number is small and the other is large.
    Pairs: (10, 10), (100000, 100000). Singles: 1, 100000.
    nums = [10, 100000, 10, 100000, 1]
    """
    nums = [10, 100000, 10, 100000, 1]
    result = single_number3(nums)
    assert set(result) == {1, 100000}

def test_edge_case_only_two_elements():
    """
    Tests the minimum valid input size (N=2), where both elements are singles.
    nums = [5, 8]
    """
    nums = [5, 8]