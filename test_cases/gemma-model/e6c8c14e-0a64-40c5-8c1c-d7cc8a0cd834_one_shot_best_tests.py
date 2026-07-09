import pytest
from source_module import naive_cut_rod_recursive, top_down_cut_rod, _top_down_cut_rod_recursive, bottom_up_cut_rod, _enforce_args

def test_naive_cut_rod_recursive_example_4():
    """Tests naive_cut_rod_recursive with the example case n=4."""
    prices = [1, 5, 8, 9]
    expected = 10
    assert naive_cut_rod_recursive(4, prices) == expected

def test_naive_cut_rod_recursive_example_10():
    """Tests naive_cut_rod_recursive with the example case n=10."""
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    expected = 30
    assert naive_cut_rod_recursive(10, prices) == expected

def test_naive_cut_rod_recursive_base_case_zero():
    """Tests naive_cut_rod_recursive for rod length n=0."""
    prices = [1, 5, 8, 9]
    assert naive_cut_rod_recursive(0, prices) == 0

def test_naive_cut_rod_recursive_edge_case_small_n():
    """Tests naive_cut_rod_recursive for a small rod length where only one cut is possible."""
    # Rod length 1, price [1]
    prices = [1]
    assert naive_cut_rod_recursive(1, prices) == 1

def test_naive_cut_rod_recursive_edge_case_no_prices():
    """Tests naive_cut_rod_recursive when prices list is empty (should fail due to enforce_args)."""
    with pytest.raises(ValueError):
        naive_cut_rod_recursive(1, [])

def test_top_down_cut_rod_example_4():
    """Tests top_down_cut_rod with the example case n=4."""
    prices = [1, 5, 8, 9]
    expected = 10
    assert top_down_cut_rod(4, prices) == expected

def test_top_down_cut_rod_example_10():
    """Tests top_down_cut_rod with the example case n=10."""
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    expected = 30
    assert top_down_cut_rod(10, prices) == expected

def test_top_down_cut_rod_base_case_zero():
    """Tests top_down_cut_rod for rod length n=0."""
    prices = [1, 5, 8, 9]
    assert top_down_cut_rod(0, prices) == 0

def test_top_down_cut_rod_edge_case_n_greater_than_prices():
    """Tests top_down_cut_rod when n > len(prices), expecting ValueError from enforce_args."""
    prices = [1, 5]
    with pytest.raises(ValueError) as excinfo:
        top_down_cut_rod(3, prices)
    assert "length of prices = 2" in str(excinfo.value)

def test_bottom_up_cut_rod_example_4():
    """Tests bottom_up_cut_rod with the example case n=4."""
    prices = [1, 5, 8, 9]
    expected = 10
    assert bottom_up_cut_rod(4, prices) == expected

def test_bottom_up_cut_rod_example_10():
    """Tests bottom_up_cut_rod with the example case n=10."""
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    expected = 30
    assert bottom_up_cut_rod(10, prices) == expected

def test_bottom_up_cut_rod_base_case_zero():
    """Tests bottom_up_cut_rod for rod length n=0."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import naive_cut_rod_recursive, top_down_cut_rod, _top_down_cut_rod_recursive, bottom_up_cut_rod, _enforce_args

def test_naive_cut_rod_recursive_edge_case_zero():
    """Test the base case for naive_cut_rod_recursive when n is 0."""
    # FIX: Ensure the base case n=0 returns 0 as expected.
    assert naive_cut_rod_recursive(0, [1, 5, 8, 9]) == 0

def test_naive_cut_rod_recursive_edge_case_small_n():
    """Test naive_cut_rod_recursive with a small rod length (n=1)."""
    # FIX: Test a small non-zero case to ensure the loop and recursion work correctly.
    # For n=1, it should check prices[0] + naive_cut_rod_recursive(0) = prices[0] + 0
    assert naive_cut_rod_recursive(1, [10]) == 10

def test_naive_cut_rod_recursive_edge_case_no_prices():
    """Test naive_cut_rod_recursive when prices list is empty (should raise ValueError)."""
    # FIX: Test the error handling in _enforce_args when prices is too short.
    with pytest.raises(ValueError):
        naive_cut_rod_recursive(1, [])

def test_top_down_cut_rod_edge_case_zero():
    """Test top_down_cut_rod with rod length n=0."""
    # FIX: Test the wrapper function for n=0.
    assert top_down_cut_rod(0, [1, 5, 8, 9]) == 0

def test_top_down_cut_rod_edge_case_small_n():
    """Test top_down_cut_rod with a small rod length (n=1)."""
    # FIX: Test a small non-zero case.
    # If prices=[p0], n=1. max_rev=[0, p0]. _top_down_cut_rod_recursive(1, ...) should return p0.
    assert top_down_cut_rod(1, [10]) == 10

def test_top_down_cut_rod_example_4():
    """Test top_down_cut_rod against the documented example for n=4."""
    # This test is kept for coverage verification, trusting the doctest.
    assert top_down_cut_rod(4, [1, 5, 8, 9]) == 10

def test_top_down_cut_rod_example_10():
    """Test top_down_cut_rod against the documented example for n=10."""
    # This test is kept for coverage verification, trusting the doctest.
    assert top_down_cut_rod(10, [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]) == 30

def test_bottom_up_cut_rod_edge_case_zero():
    """Test bottom_up_cut_rod with rod length n=0."""
    # FIX: Test the base case for bottom_up_cut_rod when n is 0.
    assert bottom_up_cut_rod(0, [1, 5, 8, 9]) == 0

def test_bottom_up_cut_rod_example_4():
    """Test bottom_up_cut_rod against the documented example for n=4."""
    # This test is kept for coverage verification, trusting the doctest.
    assert bottom_up_cut_rod(4, [1, 5, 8, 9]) == 10

def test_bottom_up_cut_rod_example_10():
    """Test bottom_up_cut_rod against the documented example for n=10."""
    # This test is kept for coverage verification, trusting the doctest.
    assert bottom_up_cut_rod(10, [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]) == 30