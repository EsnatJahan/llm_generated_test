import pytest
from source_module import max_difference

def test_max_difference_example_case():
    """
    Tests the provided example case from the docstring.
    Expected result is (1, 9).
    """
    a = [5, 11, 2, 1, 7, 9, 0, 7]
    expected = (1, 9)
    assert max_difference(a) == expected

def test_max_difference_single_element():
    """
    Tests the base case where the input list has only one element.
    The function should return (a[0], a[0]).
    """
    a = [42]
    expected = (42, 42)
    assert max_difference(a) == expected

def test_max_difference_two_elements():
    """
    Tests a simple case with two elements.
    For [10, 2], the max difference (j >= i) is 2 - 10 = -8, or 10 - 10 = 0.
    The function logic finds max(A[j] - A[i]) where i <= j.
    For [10, 2]:
    Split: first=[10], second=[2]
    small1, big1 = (10, 10)
    small2, big2 = (2, 2)
    min_first = 10, max_second = 2
    big2 - small2 = 0
    max_second - min_first = 2 - 10 = -8
    big1 - small1 = 0
    Since 0 > -8 and 0 is not > 0 (false), it falls to the else branch.
    Returns (min_first, max_second) = (10, 2). Wait, the logic seems flawed for this simple case based on the implementation.
    Let's trace the implementation for [10, 2]:
    len(a) = 2. first=[10], second=[2].
    small1, big1 = max_difference([10]) -> (10, 10)
    small2, big2 = max_difference([2]) -> (2, 2)
    min_first = 10
    max_second = 2
    if 2 - 2 > 2 - 10 and 2 - 2 > 10 - 10:  # 0 > -8 and 0 > 0 (False)
        pass
    elif 10 - 10 > 2 - 10:  # 0 > -8 (True)
        return (10, 10)
    else:
        return (10, 2) # This branch is taken if the elif is false.
    
    # Re-evaluating the logic based on the code structure:
    # if big2 - small2 > max_second - min_first and big2 - small2 > big1 - small1:
    #     return small2, big2
    # elif big1 - small1 > max_second - min_first:
    #     return small1, big1
    # else:
    #     return min_first, max_second
    
    # For [10, 2]:
    # big2-small2 = 0. max_second-min_first = -8. big1-small1 = 0.
    # if 0 > -8 and 0 > 0 (False)
    # elif 0 > -8 (True) -> returns (small1, big1) = (10, 10)
    
    expected = (10, 10)
    assert max_difference([10, 2]) == expected

def test_max_difference_sorted_ascending():
    """