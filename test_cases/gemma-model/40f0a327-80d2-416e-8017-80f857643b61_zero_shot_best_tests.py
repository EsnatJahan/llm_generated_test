import pytest
from source_module import bitwise_addition_recursive

def test_bitwise_addition_normal_case_1():
    """Tests the bitwise addition for inputs 4 and 5, expecting 9."""
    assert bitwise_addition_recursive(4, 5) == 9

def test_bitwise_addition_normal_case_2():
    """Tests the bitwise addition for inputs 8 and 9, expecting 17."""
    assert bitwise_addition_recursive(8, 9) == 17

def test_bitwise_addition_normal_case_3():
    """Tests the bitwise addition for inputs 0 and 4, expecting 4."""
    assert bitwise_addition_recursive(0, 4) == 4

def test_bitwise_addition_with_zero():
    """Tests addition where one number is zero."""
    assert bitwise_addition_recursive(10, 0) == 10
    assert bitwise_addition_recursive(0, 10) == 10

def test_bitwise_addition_no_carry():
    """Tests a case where there is no carry (e.g., 1 and 2)."""
    # 1 (01) + 2 (10) = 3 (011). XOR=3, AND=0. Should return XOR.
    assert bitwise_addition_recursive(1, 2) == 3
    # 4 (100) + 1 (001) = 5 (101). XOR=5, AND=0. Should return XOR.
    assert bitwise_addition_recursive(4, 1) == 5

def test_bitwise_addition_with_carry():
    """Tests a case where there is a carry (e.g., 4 and 5)."""
    # 4 (100) + 5 (101)
    # XOR = 1 (001)
    # AND = 4 (100)
    # Recurse: bitwise_addition_recursive(1, 4 << 1) = bitwise_addition_recursive(1, 8)
    # 1 (001) + 8 (1000)
    # XOR = 9 (1001)
    # AND = 0
    # Returns 9
    assert bitwise_addition_recursive(4, 5) == 9

def test_bitwise_addition_larger_numbers_with_carry():
    """Tests addition with larger numbers that generate multiple carries."""
    # 13 (1101) + 11 (1011)
    # XOR = 6 (0110)
    # AND = 9 (1001)
    # Recurse: bitwise_addition_recursive(6, 9 << 1) = bitwise_addition_recursive(6, 18)
    # 6 (0110) + 18 (10010)
    # XOR = 20 (10100)
    # AND = 0
    # Returns 20
    assert bitwise_addition_recursive(13, 11) == 20

def test_bitwise_addition_boundary_case_max_int_safe():
    """Tests addition near the boundary without causing overflow issues in standard Python ints."""
    large_num = 2**30
    small_num = 1
    # 2**30 + 1
    assert bitwise_addition_recursive(large_num, small_num) == large_num + 1

def test_type_error_non_integer_float():
    """Tests that a TypeError is raised when one argument is a float."""
    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive(4.5, 9)

def test_type_error_non_integer_string():
    """Tests that a TypeError is raised when one argument is a string."""
    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive('4', 9)

def test_type_error_non_integer_string_float():
    """Tests that a TypeError is raised when one argument is a string representation of a float."""

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import bitwise_addition_recursive

def test_bitwise_addition_recursive_known_values():
    """
    Test known correct values derived from docstrings to ensure base cases and recursion work correctly.
    """
    # FIX: Verifying known correct values from the provided documentation.
    assert bitwise_addition_recursive(4, 5) == 9
    assert bitwise_addition_recursive(8, 9) == 17
    assert bitwise_addition_recursive(0, 4) == 4

def test_bitwise_addition_type_error_non_int_inputs():
    """
    Test the TypeError branch when non-integer types are passed, as specified in doctests.
    """
    # FIX: Testing the TypeError condition for non-integer inputs (float and string).
    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive(4.5, 9)

    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive('4', 9)

    with pytest.raises(TypeError, match="Both arguments MUST be integers!"):
        bitwise_addition_recursive('4.5', 9)

def test_bitwise_addition_value_error_negative_inputs():
    """
    Test the ValueError branch when negative numbers are passed, as specified in doctests.
    """
    # FIX: Testing the ValueError condition for negative inputs.
    with pytest.raises(ValueError, match="Both arguments MUST be non-negative!"):
        bitwise_addition_recursive(-1, 9)

    with pytest.raises(ValueError, match="Both arguments MUST be non-negative!"):
        bitwise_addition_recursive(1, -9)

def test_bitwise_addition_recursive_with_carry_path():
    """
    Test a case that requires recursion due to a carry operation (e.g., 4 + 5 = 9).
    This covers the recursive step where carry != 0.
    """
    # FIX: Testing a case that triggers the recursive call (4 + 5).
    # 4 (0100) ^ 5 (0101) = 1 (0001)
    # 4 & 5 = 4 (0100). Carry is 4 << 1 = 8 (1000).
    # Recurse: bitwise_addition_recursive(1, 8)
    # 1 (0001) ^ 8 (1000) = 9 (1001)
    # 1 & 8 = 0. Return 9.
    assert bitwise_addition_recursive(4, 5) == 9

def test_bitwise_addition_no_carry_path():
    """
    Test a case where the bitwise AND operation results in zero (no carry),
    which should terminate the recursion immediately.
    """
    # FIX: Testing a case where carry is 0, ensuring the base case return is hit.
    # Example: 1 + 2 = 3.
    # 1 (01) ^ 2 (10) = 3 (11)
    # 1 & 2 = 0. Carry is 0. Should return bitwise_sum (3).
    assert bitwise_addition_recursive(1, 2) == 3

def test_bitwise_addition_larger_numbers_with_carry():
    """
    Test a larger number addition that involves multiple recursive steps with carries.
    This targets the uncovered path for larger inputs.
    """
    # FIX: Testing a larger number addition to ensure deep recursion and carry propagation works.
    # Test 13 + 15 = 28
    # 13 (1101) ^ 15 (1111) = 2 (0010)
    # 13 & 15 = 13 (1101). Carry is 13 << 1 = 26 (11010).
    # Recurse: bitwise_addition_recursive(2, 26)
    # 2 (00010) ^ 26 (11010) = 24 (11000)
    # 2 & 26 = 2 (00010). Carry is 2 << 1 = 4 (0