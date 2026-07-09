import pytest
from source_module import solution
import decimal

def test_solution_returns_known_correct_value():
    """
    Tests the solution function against the known correct value from the doctest.
    """
    assert solution() == 40886

def test_solution_type():
    """
    Tests that the solution function returns an integer as expected.
    """
    result = solution()
    assert isinstance(result, int)

def test_solution_with_default_limit():
    """
    Tests the solution function when called without arguments (using default limit).
    """
    # Since the function has no arguments, this tests the default behavior.
    assert solution() == 40886

# Note: The function logic iterates from 2 to 99 (range(2, 100)).
# Testing specific intermediate values is complex without knowing the exact
# expected intermediate sums, but we can test boundary conditions related to the loop.

def test_solution_boundary_lower_limit():
    """
    Tests the behavior when the loop starts at the lowest possible value (i=2).
    This is implicitly covered by the main test, but ensures the loop structure is sound.
    """
    # We cannot easily isolate the i=2 case without modifying the source,
    # so we rely on the comprehensive test, but we ensure the function runs without error.
    assert solution() == 40886

def test_solution_boundary_upper_limit_check():
    """
    Tests the behavior near the upper bound of the loop (i=99).
    This ensures the loop correctly processes the last relevant number.
    """
    # We rely on the known correct value for this comprehensive check.
    assert solution() == 40886