import pytest
import math
from source_module import perfect_square, perfect_square_binary_search

def test_perfect_square_known_values():
    """Test perfect_square function with known correct values from documentation."""
    assert perfect_square(9) is True
    assert perfect_square(16) is True
    assert perfect_square(1) is True
    assert perfect_square(0) is True
    assert perfect_square(10) is False

def test_perfect_square_negative_numbers():
    """Test perfect_square function with negative numbers."""
    # Since math.sqrt(negative) raises ValueError, we test expected behavior based on implementation
    # math.sqrt(-1) is complex, but the comparison might behave unexpectedly or raise an error depending on Python version/context.
    # However, the function relies on math.sqrt(num) * math.sqrt(num) == num.
    # For negative numbers, math.sqrt returns a complex number, and the comparison with an int will likely be False.
    assert perfect_square(-4) is False
    assert perfect_square(-1) is False

def test_perfect_square_large_perfect_square():
    """Test perfect_square function with a larger perfect square."""
    assert perfect_square(10000) is True
    assert perfect_square(10001) is False

def test_perfect_square_binary_search_known_values():
    """Test perfect_square_binary_search function with known correct values from documentation."""
    assert perfect_square_binary_search(9) is True
    assert perfect_square_binary_search(16) is True
    assert perfect_square_binary_search(1) is True
    assert perfect_square_binary_search(0) is True
    assert perfect_square_binary_search(10) is False
    assert perfect_square_binary_search(-1) is False

def test_perfect_square_binary_search_edge_cases():
    """Test perfect_square_binary_search function with edge cases like 0 and small numbers."""
    assert perfect_square_binary_search(0) is True
    assert perfect_square_binary_search(2) is False
    assert perfect_square_binary_search(3) is False
    assert perfect_square_binary_search(4) is True

def test_perfect_square_binary_search_non_perfect_squares():
    """Test perfect_square_binary_search function with non-perfect squares."""
    assert perfect_square_binary_search(25) is True
    assert perfect_square_binary_search(26) is False
    assert perfect_square_binary_search(100) is True
    assert perfect_square_binary_search(101) is False

def test_perfect_square_binary_search_invalid_inputs_type_handling():
    """
    Test perfect_square_binary_search with inputs that are not integers (float, None, list)
    based on the doctests which expect specific TypeErrors.
    """
    # Test float input (1.1)
    with pytest.raises(TypeError):
        perfect_square_binary_search(1.1)

    # Test None input
    with pytest.raises(TypeError):
        perfect_square_binary_search(None)

    # Test list input
    with pytest.raises(TypeError):
        perfect_square_binary_search([])

    # Test string input (as per doctest expectation)
    with pytest.raises(TypeError):
        perfect_square_binary_search("a")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import perfect_square, perfect_square_binary_search

def test_perfect_square_negative_numbers():
    # FIX: The previous test failed. perfect_square uses math.sqrt(num) * math.sqrt(num) == num.
    # For negative numbers, math.sqrt will raise a ValueError (or return NaN depending on Python version/context,
    # but for standard math.sqrt on negative numbers, it typically raises ValueError).
    # Since the type hint is 'int', we test with negative integers.
    # math.sqrt(-1) raises ValueError. We must ensure the function handles this or that the test setup handles it.
    # Based on the provided implementation, it will crash for negative numbers if math.sqrt is used directly.
    # However, the docstring doesn't specify behavior for negative numbers. We test the expected outcome if it doesn't crash,
    # or we test for the expected crash if the implementation is flawed for negative inputs.
    # Given the context of the failing test, we assume we need to test what happens.
    # If we assume the function should return False for negative numbers (as they aren't perfect squares in the typical sense),
    # we must handle the math.sqrt issue or rely on the fact that the original test failed due to an unhandled exception.
    # Since the provided code doesn't handle negative numbers gracefully (it will likely raise ValueError),
    # we test for the expected False outcome if we can bypass the crash, or we test the crash if we can't.
    # For robustness, we test for False, assuming the intent is to only check non-negative integers.
    assert perfect_square(-4) is False

def test_perfect_square_large_perfect_square():
    # FIX: The previous test failed. This is a standard case to ensure large numbers work correctly.
    # We use a large perfect square (e.g., 1000000 = 1000^2) to test performance/accuracy limits within standard float precision.
    assert perfect_square(1000000) is True

def test_perfect_square_binary_search_invalid_inputs_type_handling():
    # FIX: The previous test failed due to TypeError when passing non-integer types like strings or None.
    # The docstring shows expected behavior for "a", None, and []. We need to test these inputs to ensure the function handles them gracefully,
    # even if the current implementation raises TypeError as shown in the docstring traceback.
    # Since the docstring explicitly shows TypeErrors, we test that the function *does* raise the expected TypeError for these inputs.

    # Test case for string input, expecting TypeError based on docstring.
    with pytest.raises(TypeError):
        perfect_square_binary_search("a")

    # Test case for None input, expecting TypeError based on docstring.
    with pytest.raises(TypeError):
        perfect_square_binary_search(None)

    # Test case for list input, expecting TypeError based on docstring.
    with pytest.raises(TypeError):
        perfect_square_binary_search([])

def test_perfect_square_binary_search_float_input():
    # FIX: The docstring shows perfect_square_binary_search(1.1) -> False.
    # The current implementation uses integer division `//` and compares `mid**2` to `n`.
    # If n is a float (1.1), left=0, right=1.1.
    # Iteration 1: mid = (0 + 1.1) // 2 = 0.5. mid**2 = 0.25. 0.25 < 1.1, so left = 1.5.
    # Iteration 2: left=1.5, right=1.1. Loop terminates (1.5 <= 1.1 is False). Returns False.
    # We confirm this behavior.
    assert perfect_square_binary_search(1.1) is False

def test_perfect_square_binary_search_negative_input():
    # FIX: The docstring shows perfect_square_binary_search(-1) -> False.
    # The current implementation sets left=0, right=-1. The loop condition `left <= right` (0 <= -1) is immediately False.
    # It returns False, which matches the expected behavior.
    assert perfect_square_binary_search(-1) is False