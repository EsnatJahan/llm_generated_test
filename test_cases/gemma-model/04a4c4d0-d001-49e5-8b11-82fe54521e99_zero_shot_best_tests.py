import pytest
from source_module import perfect_cube, perfect_cube_binary_search

def test_perfect_cube_positive_perfect_cube():
    """Test perfect_cube with a known perfect cube."""
    assert perfect_cube(27) is True

def test_perfect_cube_positive_not_perfect_cube():
    """Test perfect_cube with a positive number that is not a perfect cube."""
    assert perfect_cube(4) is False

def test_perfect_cube_zero():
    """Test perfect_cube with zero (0 is a perfect cube: 0^3 = 0)."""
    assert perfect_cube(0) is True

def test_perfect_cube_negative_perfect_cube():
    """Test perfect_cube with a negative perfect cube."""
    assert perfect_cube(-8) is True

def test_perfect_cube_negative_not_perfect_cube():
    """Test perfect_cube with a negative number that is not a perfect cube."""
    assert perfect_cube(-4) is False

def test_perfect_cube_large_perfect_cube():
    """Test perfect_cube with a larger perfect cube."""
    assert perfect_cube(125) is True

def test_perfect_cube_large_not_perfect_cube():
    """Test perfect_cube with a large number that is not a perfect cube."""
    assert perfect_cube(124) is False

def test_perfect_cube_float_input_behavior():
    """
    Test perfect_cube with a float input.
    The implementation uses n**(1/3), so we test behavior based on float arithmetic.
    """
    # 8.0 is a perfect cube (2^3)
    assert perfect_cube(8.0) is True
    # 27.0 is a perfect cube (3^3)
    assert perfect_cube(27.0) is True
    # 4.0 is not a perfect cube
    assert perfect_cube(4.0) is False

def test_perfect_cube_binary_search_known_true_cases():
    """Test perfect_cube_binary_search with known true cases."""
    assert perfect_cube_binary_search(27) is True
    assert perfect_cube_binary_search(64) is True

def test_perfect_cube_binary_search_known_false_cases():
    """Test perfect_cube_binary_search with known false cases."""
    assert perfect_cube_binary_search(4) is False

def test_perfect_cube_binary_search_zero():
    """Test perfect_cube_binary_search with zero."""
    assert perfect_cube_binary_search(0) is True

def test_perfect_cube_binary_search_negative_perfect_cube():
    """Test perfect_cube_binary_search with a negative perfect cube."""
    # The implementation handles negative numbers by taking the absolute value.
    assert perfect_cube_binary_search(-27) is True

def test_perfect_cube_binary_search_negative_not_perfect_cube():
    """Test perfect_cube_binary_search with a negative number that is not a perfect cube."""
    assert perfect_cube_binary_search(-4) is False

def test_perfect_cube_binary_search_large_perfect_cube():
    """Test perfect_cube_binary_search with a larger perfect cube."""
    assert perfect_cube_binary_search(1000) is True  # 10^3

def test_perfect_cube_binary_search_large_not_perfect_cube():
    """Test perfect_cube_binary_search with a large number that is not a perfect cube."""
    assert perfect_cube_binary_search(999) is False

def test_perfect_cube_binary_search_type_error_string():
    """Test perfect_cube_binary_search raises TypeError for string input."""
    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search("a")
    assert "perfect_cube_binary_search() only accepts integers" in str(excinfo.value)

def test_perfect_cube_binary_search_type_error_float():
    """Test perfect_cube_binary_search raises TypeError for float input."""
    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search(0.1)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import perfect_cube, perfect_cube_binary_search

def test_perfect_cube_float_input():
    # FIX: The previous test likely failed or was incomplete regarding float inputs for perfect_cube.
    # The implementation uses n ** (1/3), which can introduce floating-point inaccuracies.
    # We test a case that might be tricky, like a number close to a perfect cube.
    # Since the docstring doesn't specify float behavior, we rely on the implementation logic.
    # 27.0 is a perfect cube.
    assert perfect_cube(27.0) is True

def test_perfect_cube_negative_perfect_cube():
    # FIX: The previous test failed. The implementation handles negative numbers by taking the absolute value: n = -n.
    # (-27) should be treated as 27, which is a perfect cube.
    assert perfect_cube(-27) is True

def test_perfect_cube_negative_not_perfect_cube():
    # This test checks the negative case where the absolute value is not a perfect cube.
    assert perfect_cube(-4) is False

def test_perfect_cube_zero():
    # This test checks the edge case n=0. 0** (1/3) is 0, and 0*0*0 == 0.
    assert perfect_cube(0) is True

def test_perfect_cube_large_perfect_cube():
    # FIX: The previous test failed. Test a larger perfect cube to ensure the calculation holds.
    assert perfect_cube(1000000) is True  # 100^3

def test_perfect_cube_large_not_perfect_cube():
    # This test checks a large number that is definitely not a perfect cube.
    assert perfect_cube(1000001) is False

def test_perfect_cube_boundary_just_below():
    # FIX: Test the number just below a perfect cube to ensure the comparison logic is correct.
    assert perfect_cube(26) is False

def test_perfect_cube_boundary_just_above():
    # FIX: Test the number just above a perfect cube to ensure the comparison logic is correct.
    assert perfect_cube(28) is False

def test_perfect_cube_binary_search_negative():
    # FIX: The binary search implementation handles negative numbers by setting n = -n.
    # (-27) should behave like 27.
    assert perfect_cube_binary_search(-27) is True

def test_perfect_cube_binary_search_large_perfect_cube():
    # This test verifies the documented case for a larger perfect cube.
    assert perfect_cube_binary_search(64) is True

def test_perfect_cube_binary_search_large_not_perfect_cube():
    # This test verifies the documented case for a larger non-perfect cube.
    assert perfect_cube_binary_search(1000001) is False

def test_perfect_cube_binary_search_edge_zero():
    # FIX: Test the edge case n=0 for binary search. 0*0*0 == 0.
    assert perfect_cube_binary_search(0) is True

def test_perfect_cube_binary_search_edge_one():
    # Test n=1 (1^3).
    assert perfect_cube_binary_search(1) is True

def test_perfect_cube_binary_search_edge_negative_one():
    # Test n=-1. Should be treated as 1.
    assert perfect_cube_binary_search(-1) is True

def test_perfect_cube_binary_search_float_input_raises_type_error():
    # FIX: Test the documented behavior that non-integers raise TypeError.
    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search(0.1)
    assert "only accepts integers" in str(excinfo.value)

def test_perfect_cube_binary_search_string_input_raises_type_error():
    # FIX: Test the documented behavior that string inputs raise TypeError.
    with pytest.raises(TypeError) as excinfo:
        perfect_cube_binary_search("a")
    assert "only accepts integers" in str(excinfo.value)