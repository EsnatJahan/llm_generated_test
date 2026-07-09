import pytest
import math
from source_module import fx, fx_derivative, get_initial_point, square_root_iterative

def test_fx_calculation():
    """Test the fx function with various inputs."""
    # fx(x, a) = x^2 - a
    assert fx(4.0, 2.0) == 14.0
    assert fx(0.0, 5.0) == -5.0
    assert fx(-3.0, 1.0) == 8.0

def test_fx_derivative():
    """Test the fx_derivative function."""
    # fx_derivative(x) = 2x
    assert fx_derivative(1.0) == 2.0
    assert fx_derivative(0.0) == 0.0
    assert fx_derivative(-5.5) == -11.0

def test_get_initial_point_perfect_squares():
    """Test get_initial_point when 'a' is a perfect square."""
    # If a=4, start=2 -> start=4. Returns 4.0
    assert get_initial_point(4.0) == 4.0
    # If a=9, start=2 -> start=4 -> start=16. Returns 16.0 (Wait, tracing logic: start=2, 2<=9, start=4, 4<=9, start=16, 16>9. Returns 16.0)
    # Re-tracing get_initial_point(9.0):
    # start = 2.0. 2 <= 9.0. start = 2.0**2 = 4.0.
    # 4.0 <= 9.0. start = 4.0**2 = 16.0.
    # 16.0 > 9.0. Returns 16.0.
    assert get_initial_point(9.0) == 16.0

def test_get_initial_point_non_perfect_squares():
    """Test get_initial_point when 'a' is not a perfect square."""
    # If a=3.0: start=2.0. 2<=3.0. start=4.0. 4>3.0. Returns 4.0
    assert get_initial_point(3.0) == 4.0
    # If a=2.0: start=2.0. 2<=2.0. start=4.0. 4>2.0. Returns 4.0
    assert get_initial_point(2.0) == 4.0

def test_get_initial_point_edge_case_zero():
    """Test get_initial_point with a very small positive number."""
    # If a=0.0: start=2.0. 2>0.0. Returns 2.0
    assert get_initial_point(0.0) == 2.0

def test_square_root_iterative_known_values():
    """Test square_root_iterative against known values from documentation."""
    # Test case: a = 4
    assert square_root_iterative(4) == 2.0
    # Test case: a = 3.2
    assert square_root_iterative(3.2) == 1.788854381999832
    # Test case: a = 140
    assert square_root_iterative(140) == 11.832159566199232

def test_square_root_iterative_convergence_property():
    """Test that the function converges correctly for a known range."""
    # Test case: all(abs(square_root_iterative(i) - math.sqrt(i)) <= 1e-14 for i in range(500)) == True
    for i in range(500):
        result = square_root_iterative(i)
        assert abs(result - math.sqrt(i)) <= 1e-14

def test_square_root_iterative_negative_input_raises_error():
    """Test that square_root_iterative raises ValueError for negative input."""
    with pytest.raises(ValueError, match="math domain error"):
        square_root_iterative(-1)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import fx, fx_derivative, get_initial_point, square_root_iterative
import math

def test_square_root_iterative_negative_input_raises_value_error():
    # FIX: The doctest shows that square_root_iterative(-1) should raise a ValueError.
    # I will test this specific branch of logic.
    with pytest.raises(ValueError, match="math domain error"):
        square_root_iterative(-1)

def test_square_root_iterative_convergence_property_all_numbers():
    # FIX: The doctest requires testing the property that the approximation is accurate for a range of integers.
    # This tests the main loop convergence logic across multiple inputs.
    assert all(abs(square_root_iterative(i) - math.sqrt(i)) <= 1e-14 for i in range(500))

def test_square_root_iterative_known_value_4():
    # FIX: Explicitly test the known value provided in the doctests for input 4.
    assert square_root_iterative(4) == 2.0

def test_square_root_iterative_known_value_3_2():
    # FIX: Explicitly test the known value provided in the doctests for input 3.2.
    expected_value = 1.788854381999832
    assert square_root_iterative(3.2) == pytest.approx(expected_value)

def test_square_root_iterative_known_value_140():
    # FIX: Explicitly test the known value provided in the doctests for input 140.
    expected_value = 11.832159566199232
    assert square_root_iterative(140) == pytest.approx(expected_value)

def test_square_root_iterative_initial_point_logic():
    # FIX: Test the internal logic of get_initial_point to ensure it finds the correct starting point.
    # Since get_initial_point is internal, I will test its behavior based on the loop condition.
    # For a non-perfect square like 3, it should find the smallest power of 2 greater than or equal to 3 (which is 4).
    # Wait, get_initial_point finds the smallest power of 2 *greater than or equal to* a.
    # If a=3: start=2. 2<=3. start=4. 4>3. Returns 4.
    # If a=4: start=2. 2<=4. start=4. 4<=4. start=16. 16>4. Returns 16.
    # Let's re-read get_initial_point: while start <= a: start = start^2.
    # If a=4: start=2. 2<=4. start=4. 4<=4. start=16. 16>4. Returns 16.
    # Wait, the doctest implies get_initial_point(4) should lead to the correct result for square_root_iterative(4) == 2.0.
    # Let's trace get_initial_point(4):
    # start = 2.0. 2.0 <= 4.0 (True). start = 2.0^2 = 4.0.
    # 4.0 <= 4.0 (True). start = 4.0^2 = 16.0.
    # 16.0 <= 4.0 (False). Returns 16.0.
    # If get_initial_point(4) returns 16.0, then square_root_iterative(4) should converge to 2.0.
    # I will test the actual return value of get_initial_point(4) based on the code logic.
    assert get_initial_point(4.0) == 16.0