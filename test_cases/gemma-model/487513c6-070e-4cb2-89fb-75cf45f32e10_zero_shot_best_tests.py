import pytest
from source_module import power

def test_power_positive_base_positive_exponent():
    """Test power calculation with positive base and positive exponent."""
    assert power(3, 4) == 81

def test_power_base_two_exponent_zero():
    """Test power calculation where the exponent is zero."""
    assert power(2, 0) == 1

def test_power_zero_base_exponent_zero():
    """Test power calculation where base is zero and exponent is zero."""
    assert power(0, 0) == 1

def test_power_zero_base_positive_exponent():
    """Test power calculation where base is zero and exponent is positive."""
    assert power(0, 1) == 0

def test_power_positive_base_positive_exponent_large():
    """Test power calculation with a moderately large base and exponent."""
    assert power(5, 6) == 15625

def test_power_large_base_large_exponent():
    """Test power calculation with a large base and exponent."""
    expected_value = 21914624432020321
    assert power(23, 12) == expected_value

def test_power_base_a_exponent_one():
    """Test power calculation with a string base and exponent one, as per doctest."""
    assert power('a', 1) == 'a'

def test_power_string_base_exponent_two_raises_type_error():
    """Test power calculation with a string base and exponent two, expecting TypeError."""
    with pytest.raises(TypeError):
        power('a', 2)

def test_power_string_base_string_exponent_raises_type_error():
    """Test power calculation with string base and string exponent, expecting TypeError."""
    with pytest.raises(TypeError):
        power('a', 'b')

def test_power_negative_exponent_raises_recursion_error():
    """Test power calculation with a positive base and a negative exponent, expecting RecursionError based on doctest."""
    # The doctest suggests power(2, -1) raises RecursionError.
    with pytest.raises(RecursionError):
        power(2, -1)

def test_power_negative_base_positive_exponent():
    """Test power calculation with a negative base and a positive exponent."""
    # Based on the recursive definition: power(base, exponent) = base * power(base, exponent - 1) if exponent else 1
    # power(-2, 3) = -2 * power(-2, 2)
    # power(-2, 2) = -2 * power(-2, 1)
    # power(-2, 1) = -2 * power(-2, 0) = -2 * 1 = -2
    # power(-2, 2) = -2 * (-2) = 4
    # power(-2, 3) = -2 * 4 = -8
    assert power(-2, 3) == -8

def test_power_negative_base_even_exponent():
    """Test power calculation with a negative base and an even exponent."""
    # power(-2, 2) should be 4
    assert power(-2, 2) == 4

def test_power_negative_base_odd_exponent():
    """Test power calculation with a negative base and an odd exponent."""
    # power(-2, 3) should be -8
    assert power(-2, 3) == -8

def test_power_negative_base_exponent_zero():
    """Test power calculation with a negative base and exponent zero."""
    # power(-5, 0) should be 1 (since exponent is 0, it returns 1)
    assert power(-5, 0) == 1

def test_power_negative_base_negative_exponent():
    """Test power calculation with a negative base and a negative exponent."""
    # This case is not explicitly defined in doctests, but mathematically it should be 1 / power(base, positive_exponent)
    # power(-2, -1) = -2 * power(-2, -2)
    # power(-2, -2) = -2 * power(-2, -3) ... leads to infinite recursion if not handled by the base case.
    # Since the implementation only checks `if exponent`, a negative exponent will recurse infinitely if the base