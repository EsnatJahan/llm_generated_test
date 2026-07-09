import pytest
from source_module import naive_cut_rod_recursive, top_down_cut_rod, _top_down_cut_rod_recursive, bottom_up_cut_rod, _enforce_args

def test_naive_cut_rod_recursive_basic_case():
    """Tests naive_cut_rod_recursive with a small rod length and prices."""
    # Example from doctest: naive_cut_rod_recursive(4, [1, 5, 8, 9]) == 10
    n = 4
    prices = [1, 5, 8, 9]
    expected = 10
    assert naive_cut_rod_recursive(n, prices) == expected

def test_naive_cut_rod_recursive_larger_case():
    """Tests naive_cut_rod_recursive with a larger rod length and prices."""
    # Example from doctest: naive_cut_rod_recursive(10, [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]) == 30
    n = 10
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    expected = 30
    assert naive_cut_rod_recursive(n, prices) == expected

def test_naive_cut_rod_recursive_zero_length():
    """Tests naive_cut_rod_recursive for a rod of length 0."""
    n = 0
    prices = [1, 5, 8]
    expected = 0
    assert naive_cut_rod_recursive(n, prices) == expected

def test_naive_cut_rod_recursive_single_piece_max():
    """Tests naive_cut_rod_recursive where the best option is selling the whole rod."""
    # If prices are [10, 1, 1], for n=3, max is max(10+0, 1+max(2), 1+max(1)) -> 10
    n = 3
    prices = [10, 1, 1]
    expected = 10
    assert naive_cut_rod_recursive(n, prices) == expected

def test_naive_cut_rod_recursive_edge_case_small_n():
    """Tests naive_cut_rod_recursive for a very small rod length (n=1)."""
    n = 1
    prices = [100]
    expected = 100
    assert naive_cut_rod_recursive(n, prices) == expected

def test_top_down_cut_rod_basic_case():
    """Tests top_down_cut_rod with a small rod length and prices."""
    # Example from doctest: top_down_cut_rod(4, [1, 5, 8, 9]) == 10
    n = 4
    prices = [1, 5, 8, 9]
    expected = 10
    assert top_down_cut_rod(n, prices) == expected

def test_top_down_cut_rod_larger_case():
    """Tests top_down_cut_rod with a larger rod length and prices."""
    # Example from doctest: top_down_cut_rod(10, [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]) == 30
    n = 10
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    expected = 30
    assert top_down_cut_rod(n, prices) == expected

def test_top_down_cut_rod_zero_length():
    """Tests top_down_cut_rod for a rod of length 0."""
    n = 0
    prices = [1, 5, 8]
    expected = 0
    assert top_down_cut_rod(n, prices) == expected

def test_bottom_up_cut_rod_basic_case():
    """Tests bottom_up_cut_rod with a small rod length and prices."""
    # Example from doctest: bottom_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import (
    naive_cut_rod_recursive,
    top_down_cut_rod,
    _top_down_cut_rod_recursive,
    bottom_up_cut_rod,
    _enforce_args
)

def test_naive_cut_rod_recursive_edge_case_zero_length():
    """Test the base case for naive_cut_rod_recursive when n=0."""
    # FIX: Ensure the base case n=0 returns 0 as per the logic.
    assert naive_cut_rod_recursive(0, [1, 5, 8]) == 0

def test_naive_cut_rod_recursive_single_piece_max():
    """Test a case where the maximum revenue comes from selling the whole rod as one piece."""
    # FIX: This test targets the failing case, ensuring the loop correctly finds the max.
    # If n=1, it should return prices[0].
    prices = [10]
    assert naive_cut_rod_recursive(1, prices) == 10

def test_naive_cut_rod_recursive_boundary_condition_n_equals_len_of_prices():
    """Test the boundary condition where n equals the length of prices."""
    # Test case where n=4, prices=[1, 5, 8, 9]. Expected: 10 (from docstring)
    prices = [1, 5, 8, 9]
    assert naive_cut_rod_recursive(4, prices) == 10

def test_naive_cut_rod_recursive_larger_case():
    """Test a larger case to ensure recursive calls handle depth correctly."""
    # Test case from docstring: n=10, prices=[1, 5, 8, 9, 10, 17, 17, 20, 24, 30]. Expected: 30
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    assert naive_cut_rod_recursive(10, prices) == 30

def test_top_down_cut_rod_basic_case():
    """Test the top-down implementation with a small set of prices."""
    # Test case from docstring: n=4, prices=[1, 5, 8, 9]. Expected: 10
    prices = [1, 5, 8, 9]
    assert top_down_cut_rod(4, prices) == 10

def test_top_down_cut_rod_larger_case():
    """Test the top-down implementation with a larger set of prices."""
    # Test case from docstring: n=10, prices=[1, 5, 8, 9, 10, 17, 17, 20, 24, 30]. Expected: 30
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    assert top_down_cut_rod(10, prices) == 30

def test_top_down_cut_rod_zero_length():
    """Test the top-down implementation with n=0."""
    # FIX: Test the n=0 case for top_down_cut_rod. It should return 0.
    prices = [1, 5, 8]
    assert top_down_cut_rod(0, prices) == 0

def test_bottom_up_cut_rod_basic_case():
    """Test the bottom-up implementation with a small set of prices."""
    # Test case from docstring: n=4, prices=[1, 5, 8, 9]. Expected: 10
    prices = [1, 5, 8, 9]
    assert bottom_up_cut_rod(4, prices) == 10

def test_bottom_up_cut_rod_larger_case():
    """Test the bottom-up implementation with a larger set of prices."""
    # Test case from docstring: n=10, prices=[1, 5, 8, 9, 10, 17, 17, 20, 24, 3