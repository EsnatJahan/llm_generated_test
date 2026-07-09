from __future__ import annotations
import pytest
from source_module import random_pivot, kth_number

def test_random_pivot_returns_element_in_list():
    """
    Test that random_pivot returns an element that is present in the input list.
    Since it uses random.choice, we test that the returned value is one of the elements.
    """
    test_list = [10, 20, 30, 40, 50]
    
    # Since random.choice is used, we check if the result is in the original list
    pivot = random_pivot(test_list)
    assert pivot in test_list

def test_kth_number_k_is_one():
    """
    Test kth_number when k=1 (finding the minimum element).
    Uses a deterministic list to ensure the result is correct regardless of pivot choice.
    """
    lst = [2, 1, 3, 4, 5]
    k = 1
    # Expected: 1
    assert kth_number(lst, k) == 1

def test_kth_number_k_is_last_element():
    """
    Test kth_number when k is the length of the list (finding the maximum element).
    Uses a deterministic list.
    """
    lst = [2, 1, 3, 4, 5]
    k = 5
    # Expected: 5
    assert kth_number(lst, k) == 5

def test_kth_number_from_doctest_case_1():
    """
    Test kth_number based on the first doctest example.
    kth_number([2, 1, 3, 4, 5], 3) should return 3.
    """
    lst = [2, 1, 3, 4, 5]
    k = 3
    expected = 3
    assert kth_number(lst, k) == expected

def test_kth_number_from_doctest_case_2():
    """
    Test kth_number based on the second doctest example.
    kth_number([2, 1, 3, 4, 5], 1) should return 1.
    """
    lst = [2, 1, 3, 4, 5]
    k = 1
    expected = 1
    assert kth_number(lst, k) == expected

def test_kth_number_from_doctest_case_3():
    """
    Test kth_number based on the third doctest example.
    kth_number([2, 1, 3, 4, 5], 5) should return 5.
    """
    lst = [2, 1, 3, 4, 5]
    k = 5
    expected = 5
    assert kth_number(lst, k) == expected

def test_kth_number_from_doctest_case_4():
    """
    Test kth_number based on the fourth doctest example.
    kth_number([3, 2, 5, 6, 7, 8], 2) should return 3.
    """
    lst = [3, 2, 5, 6, 7, 8]
    k = 2
    expected = 3
    assert kth_number(lst, k) == expected

def test_kth_number_from_doctest_case_5():
    """
    Test kth_number based on the fifth doctest example (larger list).
    kth_number([25, 21, 98, 100, 76, 22, 43, 60, 89, 87], 4) should return 43.
    """
    lst = [25, 21, 98, 100, 76, 22, 43, 60, 89, 87]
    k = 4
    expected = 43
    assert kth_number(lst, k) == expected