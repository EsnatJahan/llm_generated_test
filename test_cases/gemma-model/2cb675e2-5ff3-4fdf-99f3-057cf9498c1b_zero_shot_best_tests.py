import pytest
from source_module import factorial, factorial_recursive

def test_factorial_positive_integer():
    """Test factorial calculation for a small positive integer."""
    assert factorial(1) == 1

def test_factorial_zero():
    """Test factorial calculation for 0, which should be 1."""
    assert factorial(0) == 1

def test_factorial_small_positive_integer():
    """Test factorial calculation for a small positive integer (e.g., 6)."""
    assert factorial(6) == 720

def test_factorial_larger_positive_integer():
    """Test factorial calculation for a slightly larger positive integer."""
    # 7! = 5040
    assert factorial(7) == 5040

def test_factorial_negative_input_raises_value_error():
    """Test that factorial raises ValueError for negative inputs."""
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-5)

def test_factorial_non_integer_input_raises_value_error():
    """Test that factorial raises ValueError for non-integer inputs (float)."""
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(0.1)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(1.5)

def test_factorial_large_input_consistency():
    """Test factorial calculation for a moderately large integer."""
    # 10! = 3628800
    assert factorial(10) == 3628800

def test_factorial_consistency_with_math_module():
    """Test that factorial matches math.factorial for a range of inputs."""
    for i in range(20):
        assert factorial(i) == factorial_recursive(i) # Check consistency between implementations
        assert factorial(i) == __import__('math').factorial(i)

def test_factorial_recursive_positive_integer():
    """Test factorial_recursive calculation for a small positive integer."""
    assert factorial_recursive(1) == 1
    assert factorial_recursive(6) == 720

def test_factorial_recursive_zero():
    """Test factorial_recursive calculation for 0."""
    assert factorial_recursive(0) == 1

def test_factorial_recursive_larger_integer():
    """Test factorial_recursive calculation for a larger integer."""
    assert factorial_recursive(5) == 120

def test_factorial_recursive_negative_input_raises_value_error():
    """Test that factorial_recursive raises ValueError for negative inputs."""
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-10)

def test_factorial_recursive_non_integer_input_raises_value_error():
    """Test that factorial_recursive raises ValueError for non-integer inputs."""
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive(1.5)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive("a")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import factorial, factorial_recursive

def test_factorial_positive_integer():
    """Test factorial calculation for a small positive integer."""
    # FIX: This test is likely passing, but ensuring the basic functionality is covered.
    assert factorial(5) == 120

def test_factorial_zero():
    """Test factorial calculation for 0, which should be 1."""
    # FIX: This test is likely passing, but ensuring the base case for 0 is correct.
    assert factorial(0) == 1

def test_factorial_one():
    """Test factorial calculation for 1, which should be 1."""
    # FIX: This test is likely passing, but ensuring the base case for 1 is correct.
    assert factorial(1) == 1

def test_factorial_small_positive_integer():
    """Test factorial calculation for a small positive integer (e.g., 6)."""
    # FIX: This test is likely passing, but ensuring a standard case works.
    assert factorial(6) == 720

def test_factorial_larger_positive_integer_consistency():
    """Test factorial calculation for a larger positive integer to check general loop logic."""
    # FIX: This test is likely passing, but ensuring the loop handles larger numbers correctly.
    assert factorial(10) == 3628800

def test_factorial_negative_input_raises_value_error():
    """Test that factorial raises ValueError for negative inputs."""
    # FIX: This test failed previously. We assert that calling factorial with a negative number raises ValueError.
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-10)

def test_factorial_non_integer_input_raises_value_error():
    """Test that factorial raises ValueError for non-integer inputs (float)."""
    # FIX: This test failed previously. We assert that calling factorial with a float raises ValueError.
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(0.1)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial(1.5)

def test_factorial_non_integer_input_recursive_raises_value_error():
    """Test that factorial_recursive raises ValueError for non-integer inputs."""
    # FIX: Testing the recursive version for non-integer input to ensure its type check works.
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive(0.5)
    with pytest.raises(ValueError, match="factorial() only accepts integral values"):
        factorial_recursive("a")

def test_factorial_recursive_zero():
    """Test factorial_recursive calculation for 0."""
    # FIX: Testing the recursive version for 0.
    assert factorial_recursive(0) == 1

def test_factorial_recursive_one():
    """Test factorial_recursive calculation for 1."""
    # FIX: Testing the recursive version for 1.
    assert factorial_recursive(1) == 1

def test_factorial_recursive_small_positive_integer():
    """Test factorial_recursive calculation for a small positive integer (e.g., 6)."""
    # FIX: Testing the recursive version for a standard case.
    assert factorial_recursive(6) == 720

def test_factorial_recursive_larger_positive_integer_consistency():
    """Test factorial_recursive calculation for a larger positive integer."""
    # FIX: Testing the recursive version for a larger number.
    assert factorial_recursive(10) == 3628800

def test_factorial_recursive_negative_input_raises_value_error():
    """Test that factorial_recursive raises ValueError for negative inputs."""
    # FIX: Testing the recursive version for negative input to ensure its check works.
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-1)
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial_recursive(-5)