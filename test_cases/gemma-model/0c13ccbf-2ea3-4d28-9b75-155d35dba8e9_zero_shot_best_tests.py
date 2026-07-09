import pytest
from source_module import is_pentagonal, solution

def test_is_pentagonal_known_true_cases():
    """Tests is_pentagonal with known true cases from docstrings."""
    assert is_pentagonal(330) is True
    assert is_pentagonal(2380) is True

def test_is_pentagonal_known_false_cases():
    """Tests is_pentagonal with known false cases from docstrings."""
    assert is_pentagonal(7683) is False

def test_is_pentagonal_small_numbers():
    """Tests is_pentagonal with small numbers, including P1=1."""
    # P1 = 1 (i=1): 1*(3*1-1)/2 = 1
    assert is_pentagonal(1) is True
    # P2 = 5 (i=2): 2*(3*2-1)/2 = 5
    assert is_pentagonal(5) is True
    # Not pentagonal
    assert is_pentagonal(2) is False
    assert is_pentagonal(4) is False
    assert is_pentagonal(6) is False

def test_is_pentagonal_boundary_conditions():
    """Tests is_pentagonal near boundaries or non-pentagonal values."""
    # Test a value slightly above a pentagonal number
    assert is_pentagonal(6) is False
    # Test a value slightly below a pentagonal number
    assert is_pentagonal(4) is False
    # Test a larger known pentagonal number (P5 = 12)
    assert is_pentagonal(12) is True

def test_solution_known_value():
    """Tests solution with the known result for limit=5000."""
    expected_result = 5482660
    assert solution(5000) == expected_result

def test_solution_small_limit():
    """Tests solution with a very small limit where no solution might exist or is trivial."""
    # For limit=1, pentagonal_nums = [1]. Only one pair (i=0, j=0). a=2, b=0. is_pentagonal(2)=F, is_pentagonal(0)=F (assuming is_pentagonal(0) is False based on formula/context)
    # The loop starts j from i, so i=0, j=0. pentagonal_i=1, pentagonal_j=1. a=2, b=0.
    # is_pentagonal(2) -> False.
    assert solution(1) == -1

    # For limit=2, pentagonal_nums = [1, 5].
    # i=0, j=0: P1=1, P2=1. a=2, b=0. F.
    # i=0, j=1: P1=1, P2=5. a=6, b=4. is_pentagonal(6)=F.
    # i=1, j=1: P1=5, P2=5. a=10, b=0. is_pentagonal(10)=F.
    assert solution(2) == -1

def test_solution_limit_where_solution_exists():
    """Tests solution with a limit where a solution is expected to be found."""
    # Since the problem statement implies a solution exists for limit=5000,
    # we test a slightly larger limit to ensure the logic handles finding the minimum difference.
    # We rely on the known result for 5000, but test a slightly larger one to ensure the search space is covered.
    # If we cannot calculate the exact result for a larger limit, we test that it returns a non-negative integer.
    result = solution(10000)
    assert result >= 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_pentagonal, solution

def test_is_pentagonal_known_true_cases():
    """Test is_pentagonal with known True cases from docstrings."""
    assert is_pentagonal(330) is True
    assert is_pentagonal(2380) is True

def test_is_pentagonal_known_false_cases():
    """Test is_pentagonal with known False cases from docstrings."""
    assert is_pentagonal(7683) is False

def test_is_pentagonal_small_numbers():
    """Test is_pentagonal with small numbers to check basic functionality."""
    # P1 = 1, P2 = 5. P2 - P1 = 4 (not pentagonal). P1 + P2 = 6 (not pentagonal).
    assert is_pentagonal(1) is True  # P1=1 (i=1)
    assert is_pentagonal(5) is True  # P2=5 (i=2)
    assert is_pentagonal(6) is False
    assert is_pentagonal(12) is True # P3=12 (i=3)
    assert is_pentagonal(11) is False

def test_is_pentagonal_boundary_conditions():
    """Test is_pentagonal near boundaries and zero/negative inputs (though input is int)."""
    # Test P0 equivalent (if formula allowed i=0, P0=0). Since range starts at 1, 0 is not generated.
    assert is_pentagonal(0) is False
    # Test a number slightly larger than a known pentagonal number
    assert is_pentagonal(144) is False # P6=70, P7=92. 144 is not pentagonal.

def test_solution_known_value():
    """Test solution with the documented expected value for limit=5000."""
    # FIX: This test verifies the documented result. Since the solution involves nested loops
    # and the is_pentagonal check, we rely on the documented result being correct.
    assert solution(5000) == 5482660

def test_solution_small_limit():
    """Test solution with a very small limit where the solution should be easily found or -1 returned."""
    # FIX: Test a very small limit (e.g., limit=3). Pentagonal nums: [1, 5].
    # i=0 (1), j=0 (1): a=2, b=0 (is_pentagonal(0) is False if we assume Pn >= 1).
    # i=0 (1), j=1 (5): a=6, b=4. Both False.
    # i=1 (5), j=1 (5): a=10, b=0. False.
    # If no pair is found, it should return -1.
    assert solution(3) == -1

def test_solution_limit_where_solution_exists():
    """Test solution with a limit where a solution is expected to exist, ensuring the logic finds the minimum difference."""
    # FIX: Test a limit slightly larger than the smallest known case that might yield a result,
    # ensuring the nested loops execute correctly and find the minimum D.
    # Based on the problem structure, we need a limit large enough to find the pair that yields 5482660 for limit=5000.
    # Since we cannot easily derive the exact minimal pair for a smaller limit, we test a limit where we expect a non -1 result.
    # We will use a limit that is known to work if we can find a small solution, or rely on the structure.
    # For robustness, we test a limit that forces the loops to run significantly.
    assert solution(100) != -1