import pytest
from source_module import max_product_subarray

def test_max_product_subarray_example_one():
    """Tests the example case [2, 3, -2, 4] which should yield 6."""
    assert max_product_subarray([2, 3, -2, 4]) == 6

def test_max_product_subarray_example_two_with_zero():
    """Tests the case (-2, 0, -1) which should yield 0."""
    assert max_product_subarray((-2, 0, -1)) == 0

def test_max_product_subarray_example_three_complex():
    """Tests the case [2, 3, -2, 4, -1] which should yield 48."""
    assert max_product_subarray([2, 3, -2, 4, -1]) == 48

def test_max_product_subarray_single_negative():
    """Tests a list containing a single negative number [-1]. The max product is -1."""
    # Based on logic: max_till_now starts at -1. max_prod becomes -1.
    assert max_product_subarray([-1]) == -1

def test_max_product_subarray_single_zero():
    """Tests a list containing only zero [0]. Should return 0."""
    assert max_product_subarray([0]) == 0

def test_max_product_subarray_empty_list():
    """Tests an empty list [], which should return 0."""
    assert max_product_subarray([]) == 0

def test_max_product_subarray_none_input():
    """Tests None input, which should return 0 based on doctest."""
    assert max_product_subarray(None) == 0

def test_max_product_subarray_empty_string_input():
    """Tests an empty string input, which should return 0 based on doctest."""
    # Note: The function explicitly checks for list/tuple and int elements,
    # so passing an empty string "" will trigger the ValueError check.
    with pytest.raises(ValueError, match="numbers must be an iterable of integers"):
        max_product_subarray("")

def test_max_product_subarray_non_integer_elements():
    """Tests input containing floats, which should raise ValueError."""
    with pytest.raises(ValueError, match="numbers must be an iterable of integers"):
        max_product_subarray([2, 3, -2, 4.5, -1])

def test_max_product_subarray_non_integer_type():
    """Tests input containing non-integer types, which should raise ValueError."""
    with pytest.raises(ValueError, match="numbers must be an iterable of integers"):
        max_product_subarray(["a", 3, -2])

def test_max_product_subarray_all_positive():
    """Tests a list of all positive integers."""
    assert max_product_subarray([1, 2, 3, 4]) == 24

def test_max_product_subarray_all_negative():
    """Tests a list of all negative integers."""
    # [-2, -3, -4]. Max product is (-2)*(-3) = 6.
    assert max_product_subarray([-2, -3, -4]) == 6

def test_max_product_subarray_mixed_signs_max_at_start():
    """Tests a case where the max product is achieved early."""
    # [5, -2, 1, 3]. Max product is 5 * (-2) = -10 (if we consider only prefix)
    # Correct logic:
    # i=0: max_till_now=5, min_till_now=5, max_prod=5
    # i=1 (-2): max_till_now=max(-2, 5*-2)=-2, min_till_now=min(-2, 5*-2)=-10, max_prod=5
    # i=2 (1): max_till_now=max(1, -2*1)=1, min_till_now=min(1, -10*1)=-10, max_prod=5
    # i=3 (3): max_till_now=max(3, 1*3)=3, min_till_now=min(3, -10*3)=-30, max_prod=5
    # Wait, the expected result for