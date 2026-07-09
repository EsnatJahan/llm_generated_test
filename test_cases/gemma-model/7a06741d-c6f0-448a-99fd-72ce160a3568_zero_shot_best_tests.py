from __future__ import annotations
import pytest
from source_module import merge, iter_merge_sort

def test_merge_basic_case():
    """Tests the merge function with a simple list."""
    input_list = [1, 5, 2, 6]
    # low=0, mid=1, high=1. left=[1], right=[5, 2, 6]. result=[1, 2, 5, 6]
    # The implementation modifies input_list in place and returns it.
    expected = [1, 2, 5, 6]
    result = merge(input_list, 0, 1, 3)
    assert result == expected

def test_merge_left_smaller_than_right():
    """Tests merge when the left half elements are smaller."""
    input_list = [1, 3, 5, 7]
    # low=0, mid=2, high=3. left=[1, 3, 5], right=[7]
    expected = [1, 3, 5, 7]
    result = merge(input_list, 0, 2, 3)
    assert result == expected

def test_merge_right_smaller_than_left():
    """Tests merge when the right half elements are smaller."""
    input_list = [7, 5, 3, 1]
    # low=0, mid=2, high=3. left=[7, 5, 3], right=[1]
    expected = [1, 3, 5, 7]
    result = merge(input_list, 0, 2, 3)
    assert result == expected

def test_merge_with_duplicates():
    """Tests merge function with duplicate elements."""
    input_list = [2, 1, 2, 1]
    # low=0, mid=2, high=3. left=[2, 1, 2], right=[1]
    expected = [1, 1, 2, 2]
    result = merge(input_list, 0, 2, 3)
    assert result == expected

def test_merge_empty_list_handling():
    """Tests merge function behavior when one partition is empty (implicitly handled by loop condition)."""
    input_list = [1, 2, 3]
    # low=0, mid=1, high=2. left=[1], right=[2, 3].
    expected = [1, 2, 3]
    result = merge(input_list, 0, 1, 2)
    assert result == expected

def test_iter_merge_sort_empty_list():
    """Tests iter_merge_sort with an empty list."""
    input_list = []
    expected = []
    result = iter_merge_sort(input_list)
    assert result == expected

def test_iter_merge_sort_single_element():
    """Tests iter_merge_sort with a single element list."""
    input_list = [6]
    expected = [6]
    result = iter_merge_sort(input_list)
    assert result == expected

def test_iter_merge_sort_already_sorted():
    """Tests iter_merge_sort with an already sorted list of integers."""
    input_list = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    result = iter_merge_sort(input_list)
    assert result == expected

def test_iter_merge_sort_reverse_sorted_integers():
    """Tests iter_merge_sort with a reverse sorted list of integers."""
    input_list = [4, 3, 2, 1]
    expected = [1, 2, 3, 4]
    result = iter_merge_sort(input_list)
    assert result == expected

def test_iter_merge_sort_unsorted_integers_complex():
    """Tests iter_merge_sort with a complex unsorted list of integers."""
    input_list = [5, 9, 8, 7, 1, 2, 7]
    expected = [1, 2, 5, 7, 7, 8, 9]
    result = iter_merge_sort(input_list)
    assert result == expected

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import merge, iter_merge_sort

def test_iter_merge_sort_complex_case():
    """
    Test case derived from doctest: iter_merge_sort([5, 9, 8, 7, 1, 2, 7]) -> [1, 2, 5, 7, 7, 8, 9]
    This tests the main iterative merge sort logic with duplicates and mixed numbers.
    """
    input_list = [5, 9, 8, 7, 1, 2, 7]
    expected = [1, 2, 5, 7, 7, 8, 9]
    assert iter_merge_sort(input_list) == expected

def test_iter_merge_sort_reverse_sorted_list():
    """
    Test case derived from doctest: iter_merge_sort([4, 3, 2, 1]) -> [1, 2, 3, 4]
    Tests a list sorted in reverse order.
    """
    input_list = [4, 3, 2, 1]
    expected = [1, 2, 3, 4]
    assert iter_merge_sort(input_list) == expected

def test_iter_merge_sort_reverse_sorted_with_duplicates():
    """
    Test case derived from doctest: iter_merge_sort([5, 4, 3, 2, 1]) -> [1, 2, 3, 4, 5]
    Tests a list sorted in reverse order with no duplicates.
    """
    input_list = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert iter_merge_sort(input_list) == expected

def test_iter_merge_sort_string_alphabetical_reverse():
    """
    Test case derived from doctest: iter_merge_sort(['c', 'b', 'a']) -> ['a', 'b', 'c']
    Tests sorting of strings in reverse alphabetical order.
    """
    input_list = ['c', 'b', 'a']
    expected = ['a', 'b', 'c']
    assert iter_merge_sort(input_list) == expected

def test_iter_merge_sort_string_input():
    """
    Test case derived from doctest: iter_merge_sort('cba') -> ['a', 'b', 'c']
    Tests behavior when input is a string (which is iterable).
    """
    input_list = 'cba'
    expected = ['a', 'b', 'c']
    assert iter_merge_sort(input_list) == expected

def test_iter_merge_sort_float_numbers():
    """
    Test case derived from doctest: iter_merge_sort([0.3, 0.2, 0.1]) -> [0.1, 0.2, 0.3]
    Tests sorting of floating-point numbers.
    """
    input_list = [0.3, 0.2, 0.1]
    expected = [0.1, 0.2, 0.3]
    assert iter_merge_sort(input_list) == expected

def test_iter_merge_sort_negative_numbers():
    """
    Test case derived from doctest: iter_merge_sort([-2, -9, -1, -4]) -> [-9, -4, -2, -1]
    Tests sorting of negative integers.
    """
    input_list = [-2, -9, -1, -4]
    expected = [-9, -4, -2, -1]
    assert iter_merge_sort(input_list) == expected

def test_iter_merge_sort_mixed_floats_and_integers():
    """
    Test case derived from doctest: iter_merge_sort([1.1, 1, 0.0, -1, -1.1]) -> [-1.1, -1, 0.0, 1, 1.1]
    Tests sorting of mixed positive, negative, and zero floats/integers.
    """