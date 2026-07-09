import pytest
from source_module import binary_or

def test_binary_or_standard_case_1():
    """Test binary_or with inputs 25 and 32, matching doctest."""
    assert binary_or(25, 32) == '0b111001'

def test_binary_or_standard_case_2():
    """Test binary_or with inputs 37 and 50, matching doctest."""
    assert binary_or(37, 50) == '0b110111'

def test_binary_or_standard_case_3():
    """Test binary_or with inputs 21 and 30, matching doctest."""
    assert binary_or(21, 30) == '0b11111'

def test_binary_or_standard_case_4():
    """Test binary_or with inputs 58 and 73, matching doctest."""
    assert binary_or(58, 73) == '0b1111011'

def test_binary_or_zero_and_positive():
    """Test binary_or with 0 and 255, matching doctest."""
    assert binary_or(0, 255) == '0b11111111'

def test_binary_or_zero_and_power_of_two():
    """Test binary_or with 0 and 256, matching doctest."""
    assert binary_or(0, 256) == '0b100000000'

def test_binary_or_positive_and_positive():
    """Test binary_or with two positive integers that result in a specific pattern."""
    # Test case derived from logic: 1 (0b1) OR 2 (0b10) -> max_len=2. zip(['01', '10']) -> '1' OR '1' -> '1'
    # Let's test 1 (0b1) and 2 (0b10)
    # a_binary='1', b_binary='10'. max_len=2. zip(['1', '10']) -> (char_a='1', char_b='1') -> '1'
    assert binary_or(1, 2) == '0b1'

def test_binary_or_inputs_requiring_padding():
    """Test binary_or where inputs have different lengths, ensuring correct zero padding."""
    # 1 (0b1) and 8 (0b1000)
    # a_binary='1', b_binary='1000'. max_len=4.
    # a_binary.zfill(4) = '0001'
    # b_binary.zfill(4) = '1000'
    # zip: ('0', '1'), ('0', '0'), ('0', '0'), ('1', '0')
    # OR result: 1, 1, 1, 1 -> '1111'
    assert binary_or(1, 8) == '0b1111'

def test_binary_or_boundary_case_large_numbers():
    """Test with larger numbers to check general functionality."""
    # 10 (0b1010) and 15 (0b1111)
    # a_binary='1010', b_binary='1111'. max_len=4.
    # zip: ('1', '1'), ('0', '1'), ('1', '1'), ('0', '1')
    # OR result: 1, 1, 1, 1 -> '1111'
    assert binary_or(10, 15) == '0b1111'

def test_binary_or_raises_value_error_for_negative_a():
    """Test that ValueError is raised when the first input is negative."""
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(-1, 10)

def test_binary_or_raises_value_error_for_negative_b():
    """Test that ValueError is raised when the second input is negative."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binary_or

def test_binary_or_doc_examples():
    """
    Test the function against all provided doctest examples to ensure core logic is correct.
    This covers the known correct values.
    """
    assert binary_or(25, 32) == '0b111001'
    assert binary_or(37, 50) == '0b110111'
    assert binary_or(21, 30) == '0b11111'
    assert binary_or(58, 73) == '0b1111011'
    assert binary_or(0, 255) == '0b11111111'
    assert binary_or(0, 256) == '0b100000000'

def test_binary_or_negative_input_raises_value_error():
    """
    Test the boundary condition where one input is negative, expecting a ValueError as per doctest.
    """
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(10, -1)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(-5, 10)
    with pytest.raises(ValueError, match="the value of both inputs must be positive"):
        binary_or(-5, -10)

def test_binary_or_zero_and_positive():
    """
    Test the case where one input is zero and the other is positive, ensuring correct padding and OR logic.
    This covers the doctest binary_or(0, 255).
    """
    # 0 in binary is '0'. 255 in binary is '11111111'. Max length is 8.
    # Padded: '00000000' OR '11111111' -> '11111111'
    assert binary_or(0, 255) == '0b11111111'
    assert binary_or(255, 0) == '0b11111111'

def test_binary_or_zero_and_power_of_two():
    """
    Test the case where one input is zero and the other is a power of two (e.g., 256).
    This covers the doctest binary_or(0, 256).
    """
    # 0 in binary is '0'. 256 in binary is '100000000'. Max length is 9.
    # Padded: '000000000' OR '100000000' -> '100000000'
    assert binary_or(0, 256) == '0b100000000'
    assert binary_or(256, 0) == '0b100000000'

def test_binary_or_positive_and_positive_edge_case():
    """
    Test a case where inputs have different bit lengths and require padding, ensuring the OR logic works correctly.
    Test case: 1 (0b1) and 4 (0b100). Max length 3.
    1 padded: '001'. 4 padded: '100'. Result: '101'.
    """
    # 1 (0b1), 4 (0b100). Max length 3.
    # Padded: '001' OR '100' -> '101'
    assert binary_or(1, 4) == '0b101'