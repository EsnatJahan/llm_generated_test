import pytest
from decimal import Decimal, getcontext
from math import ceil, factorial
from source_module import pi

def test_pi_precision_10_normal_case():
    """Tests the pi function with precision 10, expecting the documented result."""
    expected = '3.14159265'
    assert pi(10) == expected

def test_pi_precision_100_large_case():
    """Tests the pi function with precision 100, expecting the documented result."""
    expected = '3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706'
    assert pi(100) == expected

def test_pi_precision_boundary_low_edge_case():
    """Tests the boundary condition for precision being 1 (minimum valid integer)."""
    # Based on the logic, precision=1 should run the loop once (ceil(1/14) = 1 iteration)
    # We rely on the function's internal logic for the exact output, but check for successful execution.
    # Since the exact expected value for pi(1) is not provided, we check if it returns a string.
    result = pi(1)
    assert isinstance(result, str)
    # We can check if it's close to the start of pi(10) for sanity, but relying on the documented behavior is safer.
    # For this test, we primarily ensure it doesn't crash and returns a string.

def test_pi_precision_just_below_iteration_threshold():
    """Tests a precision value that results in a specific number of iterations."""
    # Precision 14 should result in ceil(14/14) = 1 iteration.
    # Precision 15 should result in ceil(15/14) = 2 iterations.
    
    # Test precision 14 (1 iteration)
    result_14 = pi(14)
    assert isinstance(result_14, str)
    
    # Test precision 15 (2 iterations)
    result_15 = pi(15)
    assert isinstance(result_15, str)

def test_pi_type_error_for_non_integer_input():
    """Tests that a TypeError is raised when a non-integer is passed to pi."""
    with pytest.raises(TypeError, match="Undefined for non-integers"):
        pi(10.5)
    
    with pytest.raises(TypeError, match="Undefined for non-integers"):
        pi("hello")

def test_pi_value_error_for_negative_input():
    """Tests that a ValueError is raised when a negative integer is passed to pi."""
    with pytest.raises(ValueError, match="Undefined for non-natural numbers"):
        pi(-1)
    
    with pytest.raises(ValueError, match="Undefined for non-natural numbers"):
        pi(-10)