import pytest
from source_module import factorial, factorial_recursive

def test_factorial_zero_edge_case():
    """Test factorial calculation for the edge case n=0, which should be 1."""
    assert factorial(0) == 1
    assert factorial_recursive(0) == 1

def test_factorial_one_case():
    """Test factorial calculation for n=1, which should be 1."""
    assert factorial(1) == 1
    assert factorial_recursive(1) == 1

def test_factorial_small_positive_integer():
    """Test factorial calculation for a small positive integer (e.g., 6)."""
    # Known correct value: factorial(6) -> 720
    assert factorial(6) == 720
    assert factorial_recursive(6) == 720

def test_factorial_larger_positive_integer():
    """Test factorial calculation for a slightly larger positive integer."""
    # Test for a value like 5! = 120
    assert factorial(5) == 120
    assert factorial_recursive(5) == 120

def test_factorial_type_error_float_input():
    """Test that factorial raises ValueError when a float is passed."""
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(6.5)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(0.1)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(-1.0)

def test_factorial_negative_input_error():
    """Test that factorial raises ValueError when a negative integer is passed."""
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-5)

def test_factorial_recursive_type_error_float_input():
    """Test that factorial_recursive raises ValueError when a float is passed."""
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive(5.5)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive(0.1)

def test_factorial_recursive_negative_input_error():
    """Test that factorial_recursive raises ValueError when a negative integer is passed."""
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-10)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import factorial, factorial_recursive

def test_factorial_positive_integer_standard():
    """Test factorial calculation for a small positive integer (e.g., 6)."""
    # FIX: Ensure standard positive integer calculation is correct, based on doctest (factorial(6) == 720).
    assert factorial(6) == 720

def test_factorial_zero_edge_case():
    """Test factorial calculation for the edge case n=0, which should return 1."""
    # FIX: Test the boundary condition n=0, which is explicitly documented to return 1.
    assert factorial(0) == 1
    assert factorial_recursive(0) == 1

def test_factorial_one_case():
    """Test factorial calculation for the base case n=1, which should return 1."""
    # FIX: Test the base case n=1, which is explicitly documented to return 1.
    assert factorial(1) == 1
    assert factorial_recursive(1) == 1

def test_factorial_small_positive_integer():
    """Test factorial calculation for a small positive integer (e.g., 3)."""
    # FIX: Test a small positive integer not covered by the base cases (e.g., 3! = 6).
    assert factorial(3) == 6
    assert factorial_recursive(3) == 6

def test_factorial_larger_positive_integer():
    """Test factorial calculation for a moderately larger positive integer (e.g., 5)."""
    # FIX: Test a slightly larger positive integer to ensure the loop logic is sound. (5! = 120)
    assert factorial(5) == 120
    assert factorial_recursive(5) == 120

def test_factorial_type_error_float_input():
    """Test that factorial raises ValueError when a float is passed to factorial."""
    # FIX: Re-test the failure case documented in doctests: factorial(0.1) should raise ValueError.
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(0.1)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(1.5)

def test_factorial_negative_input_error():
    """Test that factorial raises ValueError when a negative integer is passed to factorial."""
    # FIX: Re-test the failure case documented in doctests: factorial(-1) should raise ValueError.
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-10)

def test_factorial_recursive_type_error_float_input():
    """Test that factorial_recursive raises ValueError when a float is passed."""
    # FIX: Re-test the failure case documented in doctests: factorial_recursive(0.1) should raise ValueError.
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive(0.1)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive(1.5)

def test_factorial_recursive_negative_input_error():
    """Test that factorial_recursive raises ValueError when a negative integer is passed."""
    # FIX: Re-test the failure case documented in doctests: factorial_recursive(-1) should raise ValueError.
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-5)

def test_factorial_recursive_large_number():
    """Test factorial_recursive with a slightly larger number to ensure recursion depth/logic holds."""
    # FIX: Test a slightly larger number to ensure the recursive logic works correctly. (7! = 5040)
    assert factorial_recursive(7) == 5040