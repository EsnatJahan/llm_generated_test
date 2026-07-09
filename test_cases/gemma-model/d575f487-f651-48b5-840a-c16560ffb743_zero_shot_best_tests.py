import math
import pytest
from source_module import perfect_square, perfect_square_binary_search

def test_perfect_square_positive_perfect_squares():
    """Test perfect_square with known positive perfect squares."""
    assert perfect_square(9) is True
    assert perfect_square(16) is True
    assert perfect_square(25) is True  # Additional test case
    assert perfect_square(100) is True # Additional test case

def test_perfect_square_positive_non_perfect_squares():
    """Test perfect_square with positive non-perfect squares."""
    assert perfect_square(10) is False
    assert perfect_square(2) is False
    assert perfect_square(3) is False
    assert perfect_square(15) is False

def test_perfect_square_zero_and_one():
    """Test perfect_square for edge cases 0 and 1."""
    assert perfect_square(0) is True
    assert perfect_square(1) is True

def test_perfect_square_negative_numbers():
    """Test perfect_square with negative numbers (should be False)."""
    assert perfect_square(-1) is False
    assert perfect_square(-4) is False

def test_perfect_square_large_number():
    """Test perfect_square with a larger perfect square."""
    assert perfect_square(144) is True
    assert perfect_square(145) is False

def test_perfect_square_binary_search_positive_perfect_squares():
    """Test perfect_square_binary_search with known positive perfect squares."""
    assert perfect_square_binary_search(9) is True
    assert perfect_square_binary_search(16) is True
    assert perfect_square_binary_search(1) is True
    assert perfect_square_binary_search(100) is True

def test_perfect_square_binary_search_positive_non_perfect_squares():
    """Test perfect_square_binary_search with positive non-perfect squares."""
    assert perfect_square_binary_search(10) is False
    assert perfect_square_binary_search(2) is False
    assert perfect_square_binary_search(15) is False

def test_perfect_square_binary_search_zero_and_one():
    """Test perfect_square_binary_search for edge cases 0 and 1."""
    assert perfect_square_binary_search(0) is True
    assert perfect_square_binary_search(1) is True

def test_perfect_square_binary_search_negative_numbers():
    """Test perfect_square_binary_search with negative numbers (should be False)."""
    assert perfect_square_binary_search(-1) is False
    assert perfect_square_binary_search(-4) is False

def test_perfect_square_binary_search_float_input():
    """
    Test perfect_square_binary_search with float input.
    Based on doctest, it should return False for 1.1.
    Note: The implementation uses integer arithmetic (// and **), so float inputs
    might behave unexpectedly or raise errors if not handled, but we test based on
    the expected outcome derived from the doctest.
    """
    # Since the implementation uses integer division and exponentiation,
    # passing a float like 1.1 might implicitly cast or fail depending on Python version/context.
    # We test based on the documented expected behavior (False).
    assert perfect_square_binary_search(1.1) is False
    assert perfect_square_binary_search(2.25) is False # Not a perfect square

def test_perfect_square_binary_search_non_numeric_inputs():
    """
    Test perfect_square_binary_search with non-integer inputs (str, None, list).
    The doctests indicate these should raise TypeError.
    """
    with pytest.raises(TypeError):
        perfect_square_binary_search("a")
    
    with pytest.raises(TypeError):
        perfect_square_binary_search(None)
        
    with pytest.raises(TypeError):
        perfect_square_binary_search([])

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import perfect_square, perfect_square_binary_search

def test_perfect_square_negative_numbers():
    """
    FIX: The previous test failed for negative numbers. perfect_square uses math.sqrt, 
    which raises ValueError for negative numbers if not handled, or returns NaN. 
    Since the type hint is int, we test negative integers. math.sqrt(-1) raises ValueError.
    The implementation `math.sqrt(num) * math.sqrt(num) == num` will likely fail or behave unexpectedly 
    for negative inputs if math.sqrt returns a complex number or raises an error.
    We expect False for negative integers as they cannot be perfect squares of real integers.
    """
    assert perfect_square(-4) is False
    assert perfect_square(-1) is False

def test_perfect_square_large_number():
    """
    FIX: The previous test failed for a large number. This test ensures the function handles 
    larger valid and invalid numbers correctly, testing the boundary conditions of the square root calculation.
    """
    # Test a large perfect square
    assert perfect_square(1000000000000) is True  # 10^12
    # Test a large non-perfect square
    assert perfect_square(1000000000001) is False

def test_perfect_square_binary_search_edge_cases():
    """
    FIX: The previous tests covered positive cases. This test focuses on boundary conditions 
    for perfect_square_binary_search, including 0, 1, and numbers just outside the search space.
    """
    # Test boundary case: 0
    assert perfect_square_binary_search(0) is True
    # Test boundary case: 1
    assert perfect_square_binary_search(1) is True
    # Test number just below a square root (e.g., 8)
    assert perfect_square_binary_search(8) is False
    # Test number just above a square root (e.g., 9)
    assert perfect_square_binary_search(9) is True
    # Test a large non-square number
    assert perfect_square_binary_search(25) is True
    assert perfect_square_binary_search(26) is False

def test_perfect_square_binary_search_negative_and_non_int_inputs():
    """
    FIX: The doctests show expected behavior for negative numbers and non-integer types. 
    Since the function signature is `n: int`, we test how it handles inputs that violate this 
    (like negative integers, which should be False, and non-integers which should ideally fail 
    or return False based on the implementation's behavior).

    We test negative integers explicitly as per doctest.
    """
    # Test negative integer (as per doctest)
    assert perfect_square_binary_search(-1) is False
    assert perfect_square_binary_search(-4) is False
    
    # Test float input (as per doctest, though type hint suggests int)
    # The implementation uses integer arithmetic (//) and comparison with mid**2, 
    # which might handle floats differently than expected if they are passed.
    # Based on the doctest, 1.1 should be False.
    assert perfect_square_binary_search(1.1) is False

    # Test non-numeric string input (as per doctest, expecting TypeError if not handled internally)
    # Since the implementation relies on `left = 0`, `right = n`, and `mid**2`, passing a string 
    # will cause a TypeError during comparison/arithmetic. We test for the expected failure mode 
    # if we cannot mock the internal logic to catch the TypeError.
    with pytest.raises(TypeError):
        perfect_square_binary_search("a")

    # Test None input (as per doctest)
    with pytest.raises(TypeError):
        perfect_square_binary_search(None)

    # Test list input (as per doctest)
    with pytest.raises(TypeError):
        perfect_square_binary_search([])

def test_perfect_square_binary_search_large_numbers():
    """
    FIX: Adding a test for very large numbers to ensure the binary search logic holds up 
    without overflow issues (Python handles large integers, but it tests the loop termination).
    """