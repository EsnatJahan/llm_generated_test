from __future__ import annotations
import pytest
from source_module import longest_subsequence

def test_longest_subsequence_example_1():
    """Tests the first example provided in the docstring."""
    input_array = [10, 22, 9, 33, 21, 50, 41, 60, 80]
    expected_output = [10, 22, 33, 41, 60, 80]
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_example_2():
    """Tests the second example provided in the docstring."""
    input_array = [4, 8, 7, 5, 1, 12, 2, 3, 9]
    expected_output = [1, 2, 3, 9]
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_example_3():
    """Tests the third example provided in the docstring."""
    input_array = [28, 26, 12, 23, 35, 39]
    expected_output = [12, 23, 35, 39]
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_example_4():
    """Tests the fourth example provided in the docstring."""
    input_array = [9, 8, 7, 6, 5, 7]
    expected_output = [5, 7]
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_example_5_duplicates():
    """Tests the case with identical elements."""
    input_array = [1, 1, 1]
    expected_output = [1, 1, 1]
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_empty_array():
    """Tests the edge case of an empty input array."""
    input_array = []
    expected_output = []
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_single_element():
    """Tests the boundary condition of an array with a single element."""
    input_array = [42]
    expected_output = [42]
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_strictly_decreasing():
    """Tests an array that is strictly decreasing."""
    input_array = [5, 4, 3, 2, 1]
    # The logic seems to favor the longest increasing subsequence.
    # For [5, 4, 3, 2, 1], the longest increasing subsequence is any single element,
    # but the recursive structure might yield a result based on the pivot logic.
    # Based on the logic, it should likely return the longest sequence found.
    # Let's trace: pivot=5. i=1, array[1]=4 < 5. longest_subsequence([4, 3, 2, 1]) is called.
    # ... eventually it should return a single element or the longest found.
    # Given the examples, if no increasing sequence longer than 1 exists, it should return a single element.
    # The implementation returns array if length <= 1.
    # For [5, 4, 3, 2, 1], the result should be [5] or [4] etc.
    # The provided examples suggest it finds the longest *increasing* subsequence.
    # For [5, 4, 3, 2, 1], the longest increasing subsequence is length 1.
    # The implementation returns the result of the recursive calls.
    # If we assume the expected behavior for strictly decreasing is a single element:
    assert len(longest_subsequence(input_array)) == 1

def test_longest_subsequence_strictly_increasing():
    """Tests an array that is strictly increasing."""
    input_array = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert longest_subsequence(input_array) == expected_output