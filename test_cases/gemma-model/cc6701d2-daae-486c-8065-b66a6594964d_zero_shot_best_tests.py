import pytest
import math
from source_module import fx, fx_derivative, get_initial_point, square_root_iterative

def test_fx_calculation():
    """Test the fx function for various inputs."""
    # Test case 1: x=4, a=1. Expected: 4^2 - 1 = 15
    assert fx(4.0, 1.0) == 15.0
    # Test case 2: x=0, a=5. Expected: 0^2 - 5 = -5
    assert fx(0.0, 5.0) == -5.0
    # Test case 3: x=1, a=1. Expected: 1^2 - 1 = 0
    assert fx(1.0, 1.0) == 0.0
    # Test case 4: Negative x
    assert fx(-2.0, 1.0) == 3.0

def test_fx_derivative():
    """Test the fx_derivative function."""
    # Test case 1: x=5. Expected: 2 * 5 = 10
    assert fx_derivative(5.0) == 10.0
    # Test case 2: x=0. Expected: 2 * 0 = 0
    assert fx_derivative(0.0) == 0.0
    # Test case 3: Negative x
    assert fx_derivative(-3.0) == -6.0

def test_get_initial_point_exact_squares():
    """Test get_initial_point for inputs that are perfect squares."""
    # get_initial_point(1) -> start=2.0. Loop: 2.0 > 1.0. start = 2.0^2 = 4.0. Loop: 4.0 > 1.0. Returns 4.0
    assert get_initial_point(1.0) == 4.0
    # get_initial_point(0) -> start=2.0. Loop: 2.0 > 0.0. start = 4.0. Loop: 4.0 > 0.0. Returns 4.0
    assert get_initial_point(0.0) == 4.0
    # get_initial_point(2) -> start=2.0. Loop: 2.0 <= 2.0. Returns 2.0
    assert get_initial_point(2.0) == 2.0
    # get_initial_point(3) -> start=2.0. Loop: 2.0 <= 3.0. Returns 2.0
    assert get_initial_point(3.0) == 2.0

def test_get_initial_point_non_integer():
    """Test get_initial_point for non-integer inputs."""
    # get_initial_point(1.5) -> start=2.0. Loop: 2.0 > 1.5. start = 4.0. Loop: 4.0 > 1.5. Returns 4.0
    assert get_initial_point(1.5) == 4.0
    # get_initial_point(2.5) -> start=2.0. Loop: 2.0 <= 2.5. Returns 2.0
    assert get_initial_point(2.5) == 2.0

def test_square_root_iterative_known_values():
    """Test square_root_iterative against known values from documentation."""
    # Test case 1: square_root_iterative(4) -> 2.0
    assert square_root_iterative(4.0) == 2.0
    # Test case 2: square_root_iterative(3.2) -> 1.788854381999832
    expected_3_2 = 1.788854381999832
    assert square_root_iterative(3.2) == pytest.approx(expected_3_2)
    # Test case 3: square_root_iterative(140) -> 11.832159566199232
    expected_140 = 11.832159566199232
    assert square_root_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import fx, fx_derivative, get_initial_point, square_root_iterative
import math

def test_square_root_iterative_negative_input_raises_value_error():
    # FIX: The doctest shows that square_root_iterative(-1) should raise a ValueError.
    # This test explicitly checks for the expected exception when a negative number is passed.
    with pytest.raises(ValueError, match="math domain error"):
        square_root_iterative(-1)

def test_square_root_iterative_known_values_from_docs():
    # FIX: This test verifies the known correct values provided in the docstrings.
    # We test the specific values mentioned in the docstring to ensure correctness.
    assert square_root_iterative(4) == 2.0
    assert square_root_iterative(3.2) == pytest.approx(1.788854381999832)
    assert square_root_iterative(140) == pytest.approx(11.832159566199232)

def test_square_root_iterative_convergence_for_range():
    # FIX: This test verifies the doctest condition that the iterative method converges
    # accurately for all integers up to 499.
    # We use a small tolerance check against math.sqrt for verification.
    for i in range(500):
        result = square_root_iterative(i)
        assert abs(result - math.sqrt(i)) <= 1e-14, f"Failed for i={i}: Expected close to {math.sqrt(i)}, got {result}"

def test_square_root_iterative_edge_case_zero():
    # FIX: Testing the edge case where the input 'a' is 0.
    # sqrt(0) should be 0.
    # get_initial_point(0) returns 2.0 because the loop condition is `while start <= a`.
    # If a=0, start=2.0, loop condition (2.0 <= 0) is False, returns 2.0.
    # Newton's method with a=0: value = value - value^2 / (2*value) = value - value/2 = value/2.
    # If initial value is 2.0, it converges to 0.0.
    assert square_root_iterative(0) == pytest.approx(0.0)

def test_square_root_iterative_branch_coverage_initial_point_logic():
    # FIX: This test targets the logic within get_initial_point, specifically how it finds the
    # first square greater than or equal to 'a'. This helps cover the path leading to the
    # initial value used in the iteration.
    # For a=3.2, get_initial_point(3.2) should return 4.0 (since 2.0 <= 3.2, start becomes 4.0, loop terminates).
    # This ensures the path where the initial guess is the next power of 2.
    assert get_initial_point(3.2) == 4.0
    # For a=4.0, get_initial_point(4.0) should return 4.0.
    assert get_initial_point(4.0) == 4.0
    # For a=1.0, get_initial_point(1.0) should return 2.0 (since 2.0 <= 1.0 is False).
    assert get_initial_point(1.0) == 2.0