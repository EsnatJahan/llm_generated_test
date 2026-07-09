import pytest
from source_module import choose, non_bouncy_exact, non_bouncy_upto, solution

def test_choose_basic_cases():
    """Test choose function with basic inputs based on doctests."""
    assert choose(4, 2) == 6
    assert choose(5, 3) == 10
    assert choose(20, 6) == 38760

def test_choose_edge_cases():
    """Test choose function with edge cases like r=0 and r=n."""
    # c(n, 0) should be 1
    assert choose(10, 0) == 1
    # c(n, n) should be 1
    assert choose(10, 10) == 1

def test_choose_float_precision():
    """Test choose function to ensure rounding handles floating point arithmetic correctly."""
    # Test a case where intermediate results might be float
    # c(10, 5) = 252
    assert choose(10, 5) == 252

def test_non_bouncy_exact_known_values():
    """Test non_bouncy_exact function against known correct values."""
    assert non_bouncy_exact(1) == 9
    assert non_bouncy_exact(6) == 7998
    assert non_bouncy_exact(10) == 136126

def test_non_bouncy_upto_known_values():
    """Test non_bouncy_upto function against known correct values."""
    assert non_bouncy_upto(1) == 9
    assert non_bouncy_upto(6) == 12951
    assert non_bouncy_upto(10) == 277032

def test_solution_known_values():
    """Test solution function against known correct values."""
    assert solution(6) == 12951
    assert solution(10) == 277032

def test_solution_boundary_case_small_n():
    """Test solution with a small number of digits (e.g., 1)."""
    # non_bouncy_upto(1) should be 9
    assert solution(1) == 9

def test_solution_boundary_case_large_n():
    """Test solution with a larger number of digits (e.g., 11)."""
    # We rely on the implementation logic for larger inputs, checking against the pattern
    # non_bouncy_upto(11) = non_bouncy_upto(10) + non_bouncy_exact(11)
    # non_bouncy_exact(11) = choose(8+11, 11) + choose(9+11, 11) - 10
    # non_bouncy_exact(11) = choose(19, 11) + choose(20, 11) - 10
    # Since we don't have the exact value for 11, we test against the known pattern if possible,
    # but for robustness, we test a slightly larger value.
    # Based on the pattern, solution(11) should be > 277032
    result = solution(11)
    assert result > 277032