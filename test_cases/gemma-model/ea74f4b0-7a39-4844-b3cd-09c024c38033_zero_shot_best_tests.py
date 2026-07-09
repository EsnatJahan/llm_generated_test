import pytest
from source_module import odd_even_transposition

def test_odd_even_transposition_example_1():
    """Tests the odd-even transposition sort with a reverse sorted list of integers."""
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_example_2():
    """Tests the odd-even transposition sort with mixed integers and negative numbers."""
    input_arr = [13, 11, 18, 0, -1]
    expected_output = [-1, 0, 11, 13, 18]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_example_3():
    """Tests the odd-even transposition sort with floating-point numbers."""
    input_arr = [-.1, 1.1, .1, -2.9]
    expected_output = [-2.9, -0.1, 0.1, 1.1]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_already_sorted():
    """Tests the function when the input array is already sorted."""
    input_arr = [1, 2, 3, 4, 5]
    # The algorithm should still run, but no swaps should occur if already sorted
    expected_output = [1, 2, 3, 4, 5]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_reverse_sorted():
    """Tests a strictly reverse-sorted list of even length."""
    input_arr = [10, 9, 8, 7]
    # Iteration 1 (i=0, 2): [9, 10, 7, 8] -> [7, 8, 9, 10] (after first pass)
    # Iteration 2 (i=0, 2): [7, 8, 9, 10] -> [7, 8, 9, 10] (no change)
    expected_output = [7, 8, 9, 10]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_odd_length():
    """Tests the function with an odd-length array."""
    input_arr = [3, 2, 1]
    # Iteration 1 (i=0, 2): [2, 3, 1] (swap 3, 1) -> [2, 1, 3]
    # Iteration 2 (i=0): [1, 2, 3] (swap 2, 1) -> [1, 2, 3]
    expected_output = [1, 2, 3]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_empty_list():
    """Tests the function with an empty list."""
    input_arr = []
    expected_output = []
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_single_element():
    """Tests the function with a single-element list."""
    input_arr = [42]
    expected_output = [42]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_with_duplicates():
    """Tests the function with duplicate elements."""
    input_arr = [5, 2, 5, 1]
    # Iteration 1 (i=0, 2): [2, 5, 5, 1] (swap 5, 1) -> [2, 5, 1, 5]
    # Iteration 2 (i=0, 2): [5, 2, 1, 5] (swap 2, 1) -> [5, 1, 2, 5]