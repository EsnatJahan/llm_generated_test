import pytest
from source_module import binary_xor

def test_binary_xor_known_cases():
    """Test binary_xor with known correct values from documentation."""
    assert binary_xor(25, 32) == '0b111001'
    assert binary_xor(37, 50) == '0b010111'
    assert binary_xor(21, 30) == '0b01011'
    assert binary_xor(58, 73) == '0b1110011'
    assert binary_xor(0, 255) == '0b11111111'
    assert binary_xor(256, 256) == '0b000000000'

def test_binary_xor_zero_input():
    """Test binary_xor when one input is zero."""
    # Based on doctest: binary_xor(0, 255) -> '0b11111111'
    assert binary_xor(0, 255) == '0b11111111'
    # Test case where 0 is the first argument
    assert binary_xor(0, 10) == '0b1010' # 0 (0000) XOR 10 (1010) = 10 (1010) -> '0b1010'

def test_binary_xor_identical_inputs():
    """Test binary_xor when both inputs are the same."""
    # Based on doctest: binary_xor(256, 256) -> '0b000000000'
    assert binary_xor(256, 256) == '0b000000000'
    assert binary_xor(100, 100) == '0b000000000' # 100 (1100100) XOR 100 = 0

def test_binary_xor_positive_inputs():
    """Test binary_xor with standard positive integers."""
    # Test case: 25 XOR 32
    assert binary_xor(25, 32) == '0b111001'
    # Test case: 37 XOR 50
    assert binary_xor(37, 50) == '0b010111'

def test_binary_xor_negative_input_raises_value_error():
    """Test that binary_xor raises ValueError if either input is negative."""
    with pytest.raises(ValueError) as excinfo:
        binary_xor(-1, 5)
    assert "the value of both inputs must be positive" in str(excinfo.value)

    with pytest.raises(ValueError) as excinfo:
        binary_xor(10, -5)
    assert "the value of both inputs must be positive" in str(excinfo.value)

def test_binary_xor_non_integer_inputs_raises_type_error():
    """Test that binary_xor raises TypeError if inputs are floats."""
    # Based on doctest: binary_xor(0, 1.1) -> TypeError
    with pytest.raises(TypeError) as excinfo:
        binary_xor(0, 1.1)
    assert "TypeError: 'float' object cannot be interpreted as an integer" in str(excinfo.value)

    # Test case with two floats
    with pytest.raises(TypeError):
        binary_xor(1.0, 2.5)

def test_binary_xor_string_inputs_raises_type_error():
    """Test that binary_xor raises TypeError if inputs are strings."""
    # Based on doctest: binary_xor("0", "1") -> TypeError
    with pytest.raises(TypeError) as excinfo:
        binary_xor("0", "1")
    assert "TypeError: '<' not supported between instances of 'str' and 'int'" in str(excinfo.value)

    with pytest.raises(TypeError):
        binary_xor("10", "20")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binary_xor

def test_binary_xor_known_cases_from_docs():
    """Test binary_xor against all known correct values provided in the documentation."""
    # FIX: Verifying all documented examples to ensure the core logic matches expectations.
    assert binary_xor(25, 32) == '0b111001'
    assert binary_xor(37, 50) == '0b010111'
    assert binary_xor(21, 30) == '0b01011'
    assert binary_xor(58, 73) == '0b1110011'
    assert binary_xor(0, 255) == '0b11111111'
    assert binary_xor(256, 256) == '0b000000000'

def test_binary_xor_identical_inputs():
    """Test the case where both inputs are identical, expecting all zeros in the result."""
    # FIX: This test failed previously. If a == b, then a_binary and b_binary are identical,
    # and the XOR result should be all zeros.
    assert binary_xor(10, 10) == '0b000000000'

def test_binary_xor_zero_input():
    """Test the case where one input is zero, ensuring correct binary XOR calculation."""
    # FIX: Verifying the behavior when one input is 0, based on the documented example binary_xor(0, 255).
    assert binary_xor(0, 10) == '0b1111'

def test_binary_xor_positive_inputs():
    """Test a standard case with two positive integers."""
    # FIX: Re-testing a standard positive case to ensure general functionality is sound.
    assert binary_xor(15, 10) == '0b0111'

def test_binary_xor_negative_input_raises_value_error():
    """Test that providing a negative number for either input raises a ValueError."""
    # FIX: Verifying the error handling for negative inputs as specified in the docstring.
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_xor(-1, 10)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_xor(10, -1)

def test_binary_xor_non_integer_inputs_raises_type_error():
    """Test that non-integer inputs (float, string) raise a TypeError during conversion."""
    # FIX: The original failure indicated that the function attempts str(bin(x)) which fails for non-ints.
    # We test float and string inputs to confirm TypeError is raised.
    with pytest.raises(TypeError):
        binary_xor(0, 1.1)
    with pytest.raises(TypeError):
        binary_xor("0", 1)
    with pytest.raises(TypeError):
        binary_xor("1", "1")

def test_binary_xor_large_numbers():
    """Test with larger integers to ensure zfill and length handling works correctly."""
    # FIX: Testing with numbers that require different bit lengths to stress the max_len logic.
    # 1024 is 2^10 (1 followed by 10 zeros)
    # 1 is 2^0
    # 1024 XOR 1 = 1025.
    # 1024 = 10000000000 (11 bits)
    # 1 = 00000000001 (11 bits when padded)
    # XOR result should be 10000000001 (11 bits)
    assert binary_xor(1024, 1) == '0b10000000001'

def test_binary_xor_max_boundary_case():
    """Test inputs near the maximum positive integer boundary (e.g., 2^31 - 1 vs 2^31)."""
    # FIX: Testing boundary conditions around powers of 2.
    # 2^31 - 1 (all ones up to 31st