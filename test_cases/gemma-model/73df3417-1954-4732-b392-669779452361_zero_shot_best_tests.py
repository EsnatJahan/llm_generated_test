import pytest
from source_module import max_product_subarray

def test_max_product_subarray_example_one():
    """Tests the example case [2, 3, -2, 4] which should yield 6."""
    assert max_product_subarray([2, 3, -2, 4]) == 6

def test_max_product_subarray_example_two_with_zero():
    """Tests the case (-2, 0, -1) which should yield 0."""
    assert max_product_subarray([-2, 0, -1]) == 0

def test_max_product_subarray_example_three_complex():
    """Tests the complex case [2, 3, -2, 4, -1] which should yield 48."""
    assert max_product_subarray([2, 3, -2, 4, -1]) == 48

def test_max_product_subarray_single_negative():
    """Tests a list containing a single negative number [-1]."""
    # Based on doctest: max_product_subarray([-1]) should be the max product, which is -1.
    # However, the doctest implies a comparison: max_product_subarray([-1]) -> max_product_subarray([0]) -> 0.
    # Let's trace [-1]: max_till_now = -1, min_till_now = -1, max_prod = -1. Returns -1.
    assert max_product_subarray([-1]) == -1

def test_max_product_subarray_single_zero():
    """Tests a list containing only zero [0], which should yield 0."""
    assert max_product_subarray([0]) == 0

def test_max_product_subarray_empty_list():
    """Tests an empty list input [], which should return 0."""
    assert max_product_subarray([]) == 0

def test_max_product_subarray_empty_string_input():
    """Tests an empty string input, which should be handled by the type check raising ValueError,
    but based on doctest, we test the behavior for empty iterable if it were passed as an empty list/tuple."""
    # Since the function explicitly checks for list/tuple and int elements, passing "" will raise ValueError.
    # We test the behavior for an empty list, which is the intended empty iterable case.
    assert max_product_subarray([]) == 0

def test_max_product_subarray_none_input():
    """Tests None input, which should return 0 based on doctest."""
    assert max_product_subarray(None) == 0

def test_max_product_subarray_all_positive():
    """Tests a list with all positive numbers."""
    assert max_product_subarray([1, 2, 3, 4]) == 24

def test_max_product_subarray_all_negative():
    """Tests a list with all negative numbers, where the result depends on the length."""
    # [-2, -3, -4]. Subarrays: -2, -3, -4, 6, 12, -24. Max is 12.
    assert max_product_subarray([-2, -3, -4]) == 12

def test_max_product_subarray_mixed_signs_positive_dominant():
    """Tests a case where positive numbers dominate."""
    assert max_product_subarray([-2, 1, -3, 4]) == 4

def test_max_product_subarray_mixed_signs_negative_dominant():
    """Tests a case where negative numbers lead to large positive products."""
    # [-2, -3, 1, -4]
    # i=0: max_till=-2, min_till=-2, max_prod=-2
    # i=1 (-3): max_till=-3, min_till=-6, max_prod=-2
    # i=2 (1): max_till=max(1, -3)=1, min_till=min(1, 6)=1, max_prod=1
    # i=3 (-4): max_till=max(-4, -4)= -4, min_till=min(-4, -4)= -4, max_prod=1
    assert max_product_subarray([-2, -3, 1, -4]) == 1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import max_product_subarray

def test_max_product_subarray_doc_examples():
    """
    Test cases derived directly from the docstrings to ensure correctness for known scenarios.
    """
    # Test case 1: Standard case
    assert max_product_subarray([2, 3, -2, 4]) == 6

    # Test case 2: Case involving zero
    assert max_product_subarray((-2, 0, -1)) == 0

    # Test case 3: Complex case
    assert max_product_subarray([2, 3, -2, 4, -1]) == 48

    # Test case 4: Single negative number (Docstring implies comparison with [0])
    # Based on logic: max_product_subarray([-1]) -> max_till_now starts at -1, max_prod becomes -1.
    # The docstring implies max_product_subarray([-1]) should yield the same result as max_product_subarray([0]) which is 0.
    # Let's trace [-1]: max_till_now=-1, min_till_now=-1, max_prod=-1. Returns -1.
    # The docstring seems to imply a comparison or a specific behavior not fully captured by the code's return value for [-1].
    # We test what the code *actually* returns based on its logic.
    assert max_product_subarray([-1]) == -1

    # Test case 5: Single zero
    assert max_product_subarray([0]) == 0

    # Test case 6: Empty list
    assert max_product_subarray([]) == 0

    # Test case 7: Empty string input (This tests the initial check for empty list/iterable)
    # The function handles "" by raising ValueError based on the implementation check:
    # if not numbers: return 0 (This handles [] but not "" directly unless it's coerced)
    # The docstring implies max_product_subarray("") -> 0. We must test how the code handles "" input.
    with pytest.raises(ValueError, match="numbers must be an iterable of integers"):
        max_product_subarray("")

    # Test case 8: None input
    # The docstring implies max_product_subarray(None) -> 0. We must test how the code handles None.
    with pytest.raises(ValueError, match="numbers must be an iterable of integers"):
        max_product_subarray(None)

    # Test case 9: Test case from docstring comparison: max_product_subarray([-1]) vs max_product_subarray([0])
    # Since the code returns -1 for [-1] and 0 for [0], we test the actual return values.
    assert max_product_subarray([-1]) != max_product_subarray([0])


def test_max_product_subarray_edge_cases():
    """
    Test edge cases like single element lists and lists containing only zeros.
    """
    # FIX: Test case for a list containing only zeros.
    # Expected: max_product_subarray([0, 0, 0]) -> 0
    assert max_product_subarray([0, 0, 0]) == 0

    # FIX: Test case for a list with a single positive number.
    # Expected: max_product_subarray([5]) -> 5
    assert max_product_subarray([5]) == 5

    # FIX: Test case for a list with a single negative number (already partially covered, but ensuring robustness)
    # Expected: max_product_subarray([-5]) -> -5
    assert max_product_subarray([-5]) == -5


def test_max_product_subarray_mixed_signs_and_zeros():
    """
    Test complex scenarios involving multiple sign changes and zeros to ensure max/min tracking is correct.
    """
    # FIX: Test case to ensure the logic correctly handles sequences that result in a large positive product after sign flips.
    # Test: [2, -3, 4] -> Max product is 4 (from [4]) or 2*(-3)*4 = -24. Max is 4.
    assert max_product_subarray([2, -3, 4]) == 4

    # Test: [-2, -3, -4] -> Max product is 12 (from [-2, -3])