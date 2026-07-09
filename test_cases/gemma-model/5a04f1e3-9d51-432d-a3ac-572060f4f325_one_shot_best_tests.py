import pytest
from source_module import binary_or

def test_binary_or_known_cases():
    """Test binary_or with known correct values from documentation."""
    assert binary_or(25, 32) == '0b111001'
    assert binary_or(37, 50) == '0b110111'
    assert binary_or(21, 30) == '0b11111'
    assert binary_or(58, 73) == '0b1111011'
    assert binary_or(0, 255) == '0b11111111'
    assert binary_or(0, 256) == '0b100000000'

def test_binary_or_with_zero_and_positive():
    """Test binary_or when one input is zero and the other is positive."""
    # Test case derived from documentation: binary_or(0, 255)
    assert binary_or(0, 255) == '0b11111111'
    # Test case derived from documentation: binary_or(0, 256)
    assert binary_or(0, 256) == '0b100000000'
    assert binary_or(256, 0) == '0b100000000'

def test_binary_or_with_negative_input_raises_value_error():
    """Test that binary_or raises ValueError when one input is negative."""
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(-1, 10)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(10, -5)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(-1, -1)

def test_binary_or_with_non_integer_inputs_raises_type_error():
    """Test that binary_or raises TypeError when inputs are floats."""
    # Test case derived from documentation: binary_or(0, 1.1)
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        binary_or(0, 1.1)
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        binary_or(10, 1.1)

def test_binary_or_with_string_inputs_raises_type_error():
    """Test that binary_or raises TypeError when inputs are strings."""
    # Test case derived from documentation: binary_or("0", "1")
    with pytest.raises(TypeError, match="< 'str' and 'int' not supported between instances of 'str' and 'int'"):
        binary_or("0", "1")
    with pytest.raises(TypeError, match="< 'str' and 'int' not supported between instances of 'str' and 'int'"):
        binary_or("10", "5")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binary_or

def test_binary_or_known_cases_from_docs():
    """Test the specific known values provided in the documentation."""
    # FIX: Verifying the exact expected outputs from the provided doctests.
    assert binary_or(25, 32) == '0b111001'
    assert binary_or(37, 50) == '0b110111'
    assert binary_or(21, 30) == '0b11111'
    assert binary_or(58, 73) == '0b1111011'
    assert binary_or(0, 255) == '0b11111111'
    assert binary_or(0, 256) == '0b100000000'

def test_binary_or_with_zero_and_positive():
    """Test the case involving zero and a positive integer."""
    # FIX: This test covers the zero case explicitly, which is crucial for bitwise operations.
    assert binary_or(0, 10) == '0b1010'

def test_binary_or_with_negative_input_raises_value_error():
    """Test that a ValueError is raised when one or both inputs are negative."""
    # FIX: Verifying the ValueError path based on the docstring example.
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(-1, 5)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(10, -5)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(-10, -5)

def test_binary_or_with_non_integer_inputs_raises_type_error():
    """Test that TypeError is raised when non-integer types (like float or str) are passed."""
    # FIX: The previous failing test indicated an issue with string inputs. We test float inputs explicitly.
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        binary_or(0, 1.1)
    
    # FIX: Testing string inputs as per the docstring example.
    with pytest.raises(TypeError, match="< 'str' and 'int' not supported"):
        binary_or("0", "1")
    with pytest.raises(TypeError, match="< 'str' and 'int' not supported"):
        binary_or("10", 5)

def test_binary_or_with_different_lengths():
    """Test the logic when the binary representations have different lengths, ensuring correct padding."""
    # FIX: Test case where one number is much smaller than the other to check zfill and max_len logic.
    # 1 (0b1) and 16 (0b10000)
    # Padded: 00001 and 10000
    # OR result: 10001 (0b10001)
    assert binary_or(1, 16) == '0b10001'

def test_binary_or_with_large_numbers():
    """Test with larger integers to ensure bitwise logic holds for larger numbers."""
    # FIX: Test with numbers that require more bits than the standard examples.
    # 10 (0b1010) and 15 (0b1111)
    # Padded: 01010 and 01111
    # OR result: 01111 (15)
    assert binary_or(10, 15) == '0b1111'

def test_binary_or_with_maximum_positive_int():
    """Test with a large number close to the boundary of standard integer representation."""
    # FIX: Test a number that results in a long binary string.
    # 255 (8 bits) and 1 (1 bit)
    # Padded: 11111111 and 00000001
    # OR result: 11111111 (255)