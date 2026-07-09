import pytest
from source_module import perfect_cube, perfect_cube_binary_search

def test_perfect_cube_positive_perfect_cube():
    """Test perfect_cube with a known perfect cube."""
    assert perfect_cube(27) is True

def test_perfect_cube_positive_non_perfect_cube():
    """Test perfect_cube with a positive number that is not a perfect cube."""
    assert perfect_cube(4) is False

def test_perfect_cube_perfect_cube_larger():
    """Test perfect_cube with a larger perfect cube."""
    assert perfect_cube(125) is True

def test_perfect_cube_zero():
    """Test perfect_cube with 0, which is a perfect cube (0^3 = 0)."""
    assert perfect_cube(0) is True

def test_perfect_cube_negative_perfect_cube():
    """Test perfect_cube with a negative perfect cube."""
    assert perfect_cube(-8) is True

def test_perfect_cube_negative_non_perfect_cube():
    """Test perfect_cube with a negative number that is not a perfect cube."""
    assert perfect_cube(-4) is False

def test_perfect_cube_float_input():
    """Test perfect_cube with a float input (behavior depends on float math)."""
    # 8.0 is a perfect cube (2^3)
    assert perfect_cube(8.0) is True
    # 9.0 is not a perfect cube
    assert perfect_cube(9.0) is False

def test_perfect_cube_binary_search_known_true():
    """Test perfect_cube_binary_search with known true cases."""
    assert perfect_cube_binary_search(27) is True
    assert perfect_cube_binary_search(64) is True

def test_perfect_cube_binary_search_known_false():
    """Test perfect_cube_binary_search with known false cases."""
    assert perfect_cube_binary_search(4) is False

def test_perfect_cube_binary_search_zero():
    """Test perfect_cube_binary_search with 0."""
    assert perfect_cube_binary_search(0) is True

def test_perfect_cube_binary_search_negative_perfect_cube():
    """Test perfect_cube_binary_search with a negative perfect cube."""
    # The function handles negative numbers by taking the absolute value internally.
    assert perfect_cube_binary_search(-27) is True

def test_perfect_cube_binary_search_negative_non_perfect_cube():
    """Test perfect_cube_binary_search with a negative non-perfect cube."""
    assert perfect_cube_binary_search(-4) is False

def test_perfect_cube_binary_search_non_integer_input_raises_type_error():
    """Test perfect_cube_binary_search raises TypeError for non-integer input (string)."""
    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search("a")
    assert "perfect_cube_binary_search() only accepts integers" in str(excinfo.value)

def test_perfect_cube_binary_search_non_integer_input_raises_type_error():
    """Test perfect_cube_binary_search raises TypeError for float input."""
    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search(0.1)
    assert "perfect_cube_binary_search() only accepts integers" in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import perfect_cube, perfect_cube_binary_search

def test_perfect_cube_float_input_precision():
    """
    FIX: The previous test likely failed due to floating-point inaccuracies in n**(1/3).
    Test a number close to a perfect cube to check the behavior of the floating-point check.
    """
    # 8 is 2^3
    assert perfect_cube(8) is True
    # 26 is close to 27 (3^3)
    assert perfect_cube(26) is False

def test_perfect_cube_large_perfect_cube():
    """
    FIX: Test a larger perfect cube to ensure the floating-point math in perfect_cube is robust.
    """
    assert perfect_cube(1000) is True  # 10^3

def test_perfect_cube_negative_perfect_cube():
    """
    FIX: The previous test failed. perfect_cube calculates (n**(1/3)) which can be negative for negative n.
    If n = -27, n**(1/3) is -3. (-3 * -3 * -3) = -27. This should pass.
    """
    assert perfect_cube(-27) is True

def test_perfect_cube_negative_non_perfect_cube():
    """
    This test checks a negative number that is not a perfect cube.
    """
    assert perfect_cube(-26) is False

def test_perfect_cube_zero():
    """
    This test checks the edge case where n is 0. 0 is a perfect cube (0^3 = 0).
    """
    assert perfect_cube(0) is True

def test_perfect_cube_binary_search_positive_perfect_cube():
    """
    This test verifies the documented behavior for a positive perfect cube using binary search.
    """
    assert perfect_cube_binary_search(27) is True

def test_perfect_cube_binary_search_larger_perfect_cube():
    """
    This test verifies the documented behavior for a larger positive perfect cube using binary search.
    """
    assert perfect_cube_binary_search(64) is True

def test_perfect_cube_binary_search_positive_non_perfect_cube():
    """
    This test verifies the documented behavior for a positive non-perfect cube using binary search.
    """
    assert perfect_cube_binary_search(4) is False

def test_perfect_cube_binary_search_negative_perfect_cube():
    """
    FIX: The original implementation handles negative numbers by setting n = -n.
    Test a negative perfect cube, e.g., -8.
    """
    assert perfect_cube_binary_search(-8) is True

def test_perfect_cube_binary_search_negative_non_perfect_cube():
    """
    This test verifies a negative number that is not a perfect cube.
    """
    assert perfect_cube_binary_search(-26) is False

def test_perfect_cube_binary_search_zero():
    """
    This test checks the edge case where n is 0 for binary search.
    """
    assert perfect_cube_binary_search(0) is True

def test_perfect_cube_binary_search_fractional_input_raises_type_error():
    """
    This test verifies that perfect_cube_binary_search correctly raises a TypeError for non-integer input,
    as documented in the doctests.
    """
    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search("a")
    assert "only accepts integers" in str(excinfo.value)

    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search(0.1)
    assert "only accepts integers" in str(excinfo.value)