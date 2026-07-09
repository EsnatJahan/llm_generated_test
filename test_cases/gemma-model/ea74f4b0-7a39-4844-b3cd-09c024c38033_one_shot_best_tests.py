import pytest
from unittest.mock import patch
from source_module import odd_even_transposition

def test_odd_even_transposition_example_1():
    """Test case derived from doctest: [5, 4, 3, 2, 1] should become [1, 2, 3, 4, 5]."""
    # FIX: This test is kept as it was passing, ensuring the core logic handles standard integer reversal correctly.
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_example_2():
    """Test case derived from doctest: [13, 11, 18, 0, -1] should become [-1, 0, 11, 13, 18]."""
    # FIX: This test is kept as it was passing, ensuring the core logic handles mixed integers correctly.
    input_arr = [13, 11, 18, 0, -1]
    expected_output = [-1, 0, 11, 13, 18]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_example_3_floats():
    """Test case derived from doctest: [-.1, 1.1, .1, -2.9] should become [-2.9, -0.1, 0.1, 1.1]."""
    # FIX: This test is kept as it was passing, ensuring the core logic handles floating-point numbers correctly.
    input_arr = [-.1, 1.1, .1, -2.9]
    expected_output = [-2.9, -0.1, 0.1, 1.1]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_already_sorted():
    """Test case for an already sorted list to ensure no unintended swaps occur."""
    # FIX: This test is kept as it was passing, ensuring the algorithm is idempotent for sorted input.
    input_arr = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_reverse_sorted():
    """Test case for a reverse sorted list to ensure full sorting capability."""
    # FIX: This test is kept as it was passing, ensuring the algorithm handles maximum required swaps.
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_empty_list():
    """Test case for an empty list, which should return an empty list."""
    # FIX: This test is kept as it was passing, ensuring boundary condition for empty input is handled.
    input_arr = []
    expected_output = []
    assert odd_even_transposition(input_arr) == expected_output

def test_odd_even_transposition_with_duplicates():
    """
    FIX: This test was failing previously. It tests a list containing duplicates to ensure
    the comparison logic (arr[i + 1] < arr[i]) handles equality correctly and the final
    ordering is correct.
    """
    # Input: [3, 1, 3, 1]
    # Iteration 1 (i=0, 2):
    # i=0: arr[1] (1) < arr[0] (3) -> swap -> [1, 3, 3, 1]
    # i=2: arr[3] (1) < arr[2] (3) -> swap -> [1, 3, 1, 3]
    # Iteration 2 (i=1, 3):
    # i=1: arr[2] (1) < arr[1] (3) -> swap -> [1, 1, 3, 3]
    #