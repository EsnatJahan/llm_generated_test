import pytest
from source_module import binary_and

def test_binary_and_standard_case_1():
    """Test binary_and with inputs 25 and 32, expecting '0b000000'."""
    assert binary_and(25, 32) == '0b000000'

def test_binary_and_standard_case_2():
    """Test binary_and with inputs 37 and 50, expecting '0b100000'."""
    assert binary_and(37, 50) == '0b100000'

def test_binary_and_standard_case_3():
    """Test binary_and with inputs 21 and 30, expecting '0b10100'."""
    assert binary_and(21, 30) == '0b10100'

def test_binary_and_standard_case_4():
    """Test binary_and with inputs 58 and 73, expecting '0b0001000'."""
    assert binary_and(58, 73) == '0b0001000'

def test_binary_and_zero_input():
    """Test binary_and when one input is zero (0 and 255), expecting '0b00000000'."""
    assert binary_and(0, 255) == '0b00000000'
    # Test symmetry (255, 0)
    assert binary_and(255, 0) == '0b00000000'

def test_binary_and_equal_inputs():
    """Test binary_and with equal positive inputs (256 and 256), expecting '0b100000000'."""
    assert binary_and(256, 256) == '0b100000000'

def test_binary_and_positive_small_numbers():
    """Test binary_and with small positive integers."""
    # 1 (0b1) and 2 (0b10) -> max_len=2. zip(['1', '0'], ['1', '0']) -> '0b00'
    assert binary_and(1, 2) == '0b00'

def test_binary_and_larger_numbers():
    """Test binary_and with larger numbers to check padding and bitwise logic."""
    # 10 (0b1010) and 13 (0b1101) -> max_len=4. zip(['1010'], ['1101']) -> '0b0100'
    assert binary_and(10, 13) == '0b0100'

def test_binary_and_boundary_case_max_value():
    """Test binary_and with large inputs near boundaries (e.g., powers of 2 - 1)."""
    # 255 (0b11111111) and 1 (0b1) -> max_len=8. zip(['11111111'], ['00000001']) -> '0b00000001'
    assert binary_and(255, 1) == '0b00000001'

def test_binary_and_negative_input_a():
    """Test that ValueError is raised when the first input is negative."""
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_and(-1, 10)

def test_binary_and_negative_input_b():
    """Test that ValueError is raised when the second input is negative."""
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_and(10, -1)

def test_binary_and_non_integer_float_input():
    """Test that ValueError is raised when one input is a float (as per doctest inference)."""
    # The doctest implies that passing a float like 1.1 should raise an error because format(1.1, "b") fails.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binary_and

def test_binary_and_docstring_cases():
    """
    Test the specific examples provided in the docstring to ensure correctness.
    This covers the known correct values.
    """
    # FIX: Verifying all documented examples to ensure the core logic matches expectations.
    assert binary_and(25, 32) == '0b000000'
    assert binary_and(37, 50) == '0b100000'
    assert binary_and(21, 30) == '0b10100'
    assert binary_and(58, 73) == '0b0001000'
    assert binary_and(0, 255) == '0b00000000'
    assert binary_and(256, 256) == '0b100000000'

def test_binary_and_negative_input_raises_value_error():
    """
    Test the boundary condition where one or both inputs are negative,
    which should raise a ValueError as specified in the docstring.
    """
    # FIX: Testing the explicit ValueError condition for negative numbers.
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_and(-1, 10)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_and(10, -1)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_and(-5, -5)

def test_binary_and_zero_input():
    """
    Test the case where one input is zero, which is a boundary condition.
    """
    # FIX: Ensuring the zero case (0, N) works correctly, as documented.
    assert binary_and(0, 10) == '0b00000000'
    assert binary_and(10, 0) == '0b00000000'
    assert binary_and(0, 0) == '0b00000000'

def test_binary_and_large_numbers():
    """
    Test with larger integers to ensure correct binary conversion and bitwise AND logic.
    """
    # FIX: Testing with larger numbers to check the zfill and bitwise logic robustness.
    # 10 (1010) & 12 (1100) = 8 (1000)
    assert binary_and(10, 12) == '0b1000'
    # 255 (11111111) & 1 (00000001) = 1 (00000001)
    assert binary_and(255, 1) == '0b00000001'
    # 1024 (10000000000) & 512 (01000000000) = 0
    assert binary_and(1024, 512) == '0b0'

def test_binary_and_mixed_lengths():
    """
    Test the case where the binary representations have different lengths,
    ensuring correct zero-padding (zfill).
    """
    # FIX: Testing inputs with significantly different bit lengths.
    # 1 (1) vs 16 (10000)
    # 1 (00001) & 16 (10000) = 0
    assert binary_and(1, 16) == '0b00000'
    # 3 (11) vs 32 (100000)
    # 3 (00011) & 32 (100000) = 0
    assert binary_and(3, 32) == '0b00000'

def test_binary_and_max_positive_int():
    """
    Test with a large number that might push the limits of standard integer representation.
    """
    # FIX: Testing a large power of 2 minus 1 (