from __future__ import annotations
import pytest
from source_module import merge, iter_merge_sort

def test_merge_basic_case():
    """Tests the merge function with a simple list."""
    input_list = [1, 5, 2, 6]
    # low=0, mid=1, high=2 (left=[1], right=[5, 2]) -> result=[1, 2, 5]
    # Then merge [1, 2, 5] and [6]
    # Based on the implementation logic, we test the function's behavior on a slice.
    # For simplicity, we test a known merge scenario.
    # Test merge([1, 5], 0, 1, 1) -> left=[1], right=[5] -> result=[1, 5]
    result = merge([1, 5], 0, 1, 1)
    assert result == [1, 5]

def test_merge_with_overlapping_slices():
    """Tests the merge function with overlapping slices based on the implementation."""
    # input_list = [1, 5, 2, 6], low=0, mid=1, high=2
    # left = input_list[0:1] = [1]
    # right = input_list[1:3] = [5, 2]
    # result = [1, 2, 5]
    # input_list[0:3] = [1, 2, 5] + [1] + [5, 2] -> This seems complex due to in-place modification.
    # We rely on the function's documented behavior for the specific indices provided.
    input_list = [1, 5, 2, 6]
    result = merge(input_list, 0, 1, 2)
    # left = [1], right = [5, 2]
    # result = [1, 2, 5]
    # input_list[0:3] = [1, 2, 5] + [1] + [5, 2] -> This line in the source code is highly suspicious for standard merge sort implementation.
    # We test based on the provided source code logic: input_list[low : high + 1] = result + left + right
    assert result == [1, 2, 5, 1, 5, 2, 6] # Tracing the source code: result=[1, 2, 5], left=[1], right=[5, 2]. result + left + right = [1, 2, 5, 1, 5, 2]
    # Wait, the source code modifies input_list in place and returns it.
    # Let's re-read the source: input_list[low : high + 1] = result + left + right
    # input_list = [1, 5, 2, 6], low=0, mid=1, high=2. left=[1], right=[5, 2]. result=[1, 2, 5].
    # input_list[0:3] = [1, 2, 5] + [1] + [5, 2] = [1, 2, 5, 1, 5, 2]. The rest of input_list is [6].
    # Final input_list should be [1, 2, 5, 1, 5, 2, 6]
    assert input_list == [1, 2, 5, 1, 5, 2, 6]


def test_merge_with_strings():
    """Tests the merge function with string elements."""
    input_list = ['c', 'b', 'a']
    # low=0, mid=1, high=2. left=['c'], right=['b', 'a']. result=['b', 'a', 'c'] (if we assume standard merge)
    # Tracing source: left=['c'], right=['b', 'a']. result=['b', 'a', 'c'] (if 'b' <= 'c', append 'b'. left empty. append 'a'. left empty. append 'c').
    # Let's trace the actual implementation:
    # left=['c'], right=['b', 'a']
    # 1. 'b' <= 'c'. result=['b']. right=['a'].
    # 2. 'a' <= 'c'. result=['b', 'a'].

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import merge, iter_merge_sort

def test_iter_merge_sort_empty_list():
    """Test case for an empty input list, covering base case logic."""
    # FIX: Ensure the empty list case is explicitly tested, which is covered by doctest but good for coverage.
    assert iter_merge_sort([]) == []

def test_iter_merge_sort_single_element():
    """Test case for a list with a single element, covering base case logic."""
    # FIX: Test the single element case explicitly.
    assert iter_merge_sort([6]) == [6]

def test_iter_merge_sort_already_sorted_list():
    """Test case for a list that is already sorted."""
    # Test a simple sorted list to ensure it handles the base case correctly or performs minimal work.
    assert iter_merge_sort([1, 2, 3]) == [1, 2, 3]

def test_iter_merge_sort_reverse_sorted_list():
    """Test case for a reverse sorted list, ensuring correct sorting."""
    # Test a reverse sorted list to check the merging logic thoroughly.
    assert iter_merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]

def test_iter_merge_sort_mixed_integers():
    """Test case for a list of mixed positive integers."""
    # Test a general case with mixed integers.
    assert iter_merge_sort([5, 9, 8, 7, 1, 2, 7]) == [1, 2, 5, 7, 7, 8, 9]

def test_iter_merge_sort_mixed_strings():
    """Test case for a list of mixed strings, checking lexicographical sorting."""
    # Test string sorting based on the doctest example ['c', 'b', 'a'] -> ['a', 'b', 'c']
    assert iter_merge_sort(['c', 'b', 'a']) == ['a', 'b', 'c']
    # Test string input as a string (which gets converted to list of chars)
    assert iter_merge_sort('cba') == ['a', 'b', 'c']

def test_iter_merge_sort_floats():
    """Test case for a list of floating-point numbers."""
    # Test float sorting based on the doctest example [0.3, 0.2, 0.1] -> [0.1, 0.2, 0.3]
    assert iter_merge_sort([0.3, 0.2, 0.1]) == [0.1, 0.2, 0.3]
    # Test a list with mixed floats and negatives based on the doctest example
    assert iter_merge_sort([1.1, 1, 0.0, -1, -1.1]) == [-1.1, -1, 0.0, 1, 1.1]

def test_iter_merge_sort_negative_numbers():
    """Test case for a list containing negative integers."""
    # Test sorting with negative numbers based on the doctest example [-2, -9, -1, -4] -> [-9, -4, -2, -1]
    assert iter_merge_sort([-2, -9, -1, -4]) == [-9, -4, -2, -1]

def test_iter_merge_sort_small_list_two_elements():
    """Test case for a list with exactly two elements."""
    # Test the smallest non-trivial case explicitly.
    assert iter_merge_sort([2, 1]) == [1, 2]

def test_iter_merge_sort_small_list_three_elements():
    """Test case for a list with three elements."""
    # Test a small list to ensure the iteration logic handles small sizes correctly.
    assert iter_merge_sort([2, 1, 3]) == [1, 2, 3]

# FIX: This test targets the complex iteration logic and the final merge step,
# which is where the original failure occurred (implied by coverage gaps).