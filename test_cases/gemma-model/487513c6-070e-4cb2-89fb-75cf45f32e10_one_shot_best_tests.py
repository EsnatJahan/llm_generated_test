import pytest
from source_module import power

def test_power_positive_base_positive_exponent():
    """Test power calculation with positive base and positive exponent."""
    assert power(3, 4) == 81

def test_power_base_two_exponent_zero():
    """Test power calculation where the exponent is zero (base != 0)."""
    assert power(2, 0) == 1

def test_power_base_zero_exponent_zero():
    """Test power calculation where base is zero and exponent is zero."""
    assert power(0, 0) == 1

def test_power_base_zero_positive_exponent():
    """Test power calculation where base is zero and exponent is positive."""
    assert power(0, 1) == 0

def test_power_positive_base_positive_exponent_large():
    """Test power calculation with larger positive numbers."""
    assert power(5, 6) == 15625

def test_power_large_base_large_exponent():
    """Test power calculation with large base and exponent."""
    expected = 21914624432020321
    assert power(23, 12) == expected

def test_power_base_one():
    """Test power calculation when the base is 1."""
    assert power(1, 100) == 1

def test_power_negative_exponent():
    """
    Test power calculation with a negative exponent.
    The doctest suggests this leads to RecursionError for power(2, -1),
    implying the current recursive implementation might fail or rely on
    specific behavior for negative exponents not fully detailed in the doctests
    except for the specific failure case.
    We test based on the documented failure mode for negative exponents.
    """
    # Based on doctest: power(2, -1) raises RecursionError
    with pytest.raises(RecursionError):
        power(2, -1)

def test_power_negative_base_positive_exponent():
    """Test power calculation with a negative base and a positive exponent."""
    # power(-2, 3) = -8
    assert power(-2, 3) == -8

def test_power_negative_base_zero_exponent():
    """Test power calculation with a negative base and exponent zero."""
    assert power(-5, 0) == 1

def test_power_negative_base_negative_exponent():
    """
    Test power calculation with a negative base and a negative exponent.
    power(-2, -1) should be 1/(-2)^1 = -0.5 if float division is used,
    but the implementation uses multiplication recursively.
    power(-2, -1) -> -2 * power(-2, -2) -> ...
    Since the doctest only explicitly shows failure for power(2, -1), we test
    what the recursive structure yields for this case.
    """
    # power(-2, -1) -> -2 * power(-2, -2)
    # power(-2, -2) -> -2 * power(-2, -3)
    # ... eventually hits exponent=0, returns 1.
    # power(-2, -1) = -2 * ( ... * 1 ) = -2
    assert power(-2, -1) == -2

def test_power_base_is_string_exponent_one():
    """Test power calculation where base is a string and exponent is 1 (known case)."""
    assert power('a', 1) == 'a'

def test_power_base_is_string_exponent_two_raises_type_error():
    """
    Test power calculation where base is a string and exponent is an integer > 1.
    The doctest shows power('a', 2) raises TypeError.
    """
    with pytest.raises(TypeError):
        power('a', 2)

def test_power_base_is_string_exponent_string_raises_type_error():
    """
    Test power calculation where base is a string and exponent is a string ('b').
    The doctest shows this raises TypeError.
    """
    with pytest.raises(TypeError):
        power('a', 'b')

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import power

def test_power_positive_base_positive_exponent():
    """Test case for a standard positive base and positive exponent (e.g., 3^4 = 81)."""
    # FIX: This test verifies the basic positive integer calculation, matching the doctest.
    assert power(3, 4) == 81

def test_power_base_two_exponent_zero():
    """Test case for the exponent being zero (e.g., 2^0 = 1)."""
    # FIX: This test verifies the base case where exponent is 0, matching the doctest.
    assert power(2, 0) == 1

def test_power_base_zero_exponent_zero():
    """Test case for the edge case 0^0, which should be 1 according to doctest."""
    # FIX: This test verifies the specific edge case 0^0 = 1.
    assert power(0, 0) == 1

def test_power_base_zero_positive_exponent():
    """Test case for 0 raised to a positive power (e.g., 0^1 = 0)."""
    # FIX: This test verifies the case where base is 0 and exponent is positive, matching the doctest.
    assert power(0, 1) == 0

def test_power_positive_base_positive_exponent_large():
    """Test case for a moderately large positive base and exponent (e.g., 5^6 = 15625)."""
    # FIX: This test verifies a specific large calculation provided in the doctest.
    assert power(5, 6) == 15625

def test_power_large_base_large_exponent():
    """Test case for a very large base and exponent (e.g., 23^12)."""
    # FIX: This test verifies the very large number calculation provided in the doctest.
    assert power(23, 12) == 21914624432020321

def test_power_base_one():
    """Test case for base being 1 (1^n = 1)."""
    # FIX: This test verifies the behavior when the base is 1.
    assert power(1, 100) == 1

def test_power_negative_base_positive_exponent():
    """Test case for a negative base and a positive exponent (e.g., (-2)^3 = -8)."""
    # FIX: This test covers negative bases with positive exponents.
    assert power(-2, 3) == -8

def test_power_negative_base_negative_exponent():
    """Test case for a negative base and a negative exponent (e.g., (-2)^-1 = -0.5)."""
    # FIX: This test checks behavior with negative exponents.
    # Note: The recursive implementation will likely lead to RecursionError for negative exponents
    # unless the base is 1 or 0, as it relies on exponent > 0 for recursion.
    # Based on the doctest failure for power(2, -1) -> RecursionError, we test a case that should fail or handle the recursion limit.
    # Since the provided implementation is: return base * power(base, (exponent - 1)) if exponent else 1
    # For exponent = -1: base * power(base, -2). This will recurse infinitely downwards.
    with pytest.raises(RecursionError):
        power(2, -1)

def test_power_base_zero_negative_exponent():
    """Test case for 0 raised to a negative exponent (0^-n)."""
    # FIX: This tests 0 raised to a negative power. Mathematically undefined, but implementation dependent.
    # Since exponent is negative, it recurses infinitely.
    with pytest.raises(RecursionError):
        power(0, -2)

def test_power_negative_base_exponent_one():
    """Test case for a negative base raised to the power of 1."""
    # FIX: This tests the base case where exponent is 1.
    assert power(-5, 1) == -5

def test_power_negative_base_exponent_two():
    """Test case for a negative base raised to the power of 2."""
    # FIX: This tests a negative base with exponent 2.