import pytest
from source_module import choose, non_bouncy_exact, non_bouncy_upto, solution

def test_choose_basic_cases():
    """Test choose function with known small inputs."""
    assert choose(4, 2) == 6
    assert choose(5, 3) == 10
    assert choose(20, 6) == 38760

def test_choose_edge_cases():
    """Test choose function with edge cases like r=0 or r=n."""
    # c(n, 0) should be 1
    assert choose(10, 0) == 1
    # c(n, n) should be 1
    assert choose(10, 10) == 1
    # c(n, 1) should be n
    assert choose(5, 1) == 5

def test_choose_float_precision():
    """Test choose function to ensure rounding handles float arithmetic correctly."""
    # Test a case where intermediate calculation might involve floats
    # choose(10, 5) = 252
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

def test_non_bouncy_upto_boundary_conditions():
    """Test non_bouncy_upto for boundary conditions."""
    # Test for n=0 (though range starts at 1, testing behavior near 0)
    # Based on implementation, range(1, 1) is empty, so non_bouncy_upto(0) should be 0
    assert non_bouncy_upto(0) == 0
    # Test a value between known points
    # non_bouncy_upto(2) = non_bouncy_upto(1) + non_bouncy_exact(2)
    # non_bouncy_exact(2) = choose(10, 2) + choose(11, 2) - 10
    # choose(10, 2) = 45, choose(11, 2) = 55. 45 + 55 - 10 = 90
    assert non_bouncy_upto(2) == 9 + 90

def test_solution_known_values():
    """Test solution function against known correct values."""
    assert solution(6) == 12951
    assert solution(10) == 277032

def test_solution_default_limit():
    """Test solution function with the default limit (100 digits)."""
    # Since the problem context implies googol (10^100), testing with 100 should be robust.
    # We rely on the implementation of non_bouncy_upto being correct for this.
    # We don't have a known value for solution(100), so we check if it's larger than known values.
    result = solution(100)
    assert result > solution(10)
    assert isinstance(result, int)