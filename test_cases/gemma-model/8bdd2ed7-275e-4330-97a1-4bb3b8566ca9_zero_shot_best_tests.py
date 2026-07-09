from math import log2
import pytest
from source_module import binary_count_trailing_zeros

def test_binary_count_trailing_zeros_positive_numbers():
    """Test binary_count_trailing_zeros with positive integers based on doctests."""
    # Test case: 25 (Binary: 11001, LSB is 1, so 0 trailing zeros)
    assert binary_count_trailing_zeros(25) == 0
    # Test case: 36 (Binary: 100100, LSB is 00, so 2 trailing zeros)
    assert binary_count_trailing_zeros(36) == 2
    # Test case: 16 (Binary: 10000, LSB is 0000, so 4 trailing zeros)
    assert binary_count_trailing_zeros(16) == 4
    # Test case: 58 (Binary: 111010, LSB is 0, so 1 trailing zero)
    assert binary_count_trailing_zeros(58) == 1
    # Test case: 4294967296 (2^32, Binary: 1 followed by 32 zeros, so 32 trailing zeros)
    assert binary_count_trailing_zeros(4294967296) == 32

def test_binary_count_trailing_zeros_zero():
    """Test binary_count_trailing_zeros with input 0."""
    # Test case: 0 should return 0 according to doctest
    assert binary_count_trailing_zeros(0) == 0

def test_binary_count_trailing_zeros_negative_input_raises_value_error():
    """Test that a negative integer raises a ValueError."""
    with pytest.raises(ValueError, match="Input value must be a positive integer"):
        binary_count_trailing_zeros(-10)

def test_binary_count_trailing_zeros_float_input_raises_type_error():
    """Test that a float input raises a TypeError."""
    with pytest.raises(TypeError, match="Input value must be a 'int' type"):
        binary_count_trailing_zeros(0.8)

def test_binary_count_trailing_zeros_string_input_raises_type_error():
    """Test that a string input raises a TypeError."""
    with pytest.raises(TypeError, match="Input value must be a 'int' type"):
        binary_count_trailing_zeros("0")

# --- New tests from Iteration 2 ---
from math import log2
import pytest
from unittest.mock import patch
from source_module import binary_count_trailing_zeros

def test_binary_count_trailing_zeros_doc_examples():
    """
    Test the function against all provided doctest examples to ensure core logic is correct.
    """
    # FIX: Verifying all documented positive integer cases.
    assert binary_count_trailing_zeros(25) == 0
    assert binary_count_trailing_zeros(36) == 2
    assert binary_count_trailing_zeros(16) == 4
    assert binary_count_trailing_zeros(58) == 1
    assert binary_count_trailing_zeros(4294967296) == 32
    assert binary_count_trailing_zeros(0) == 0

def test_binary_count_trailing_zeros_negative_input_raises_value_error():
    """
    Test that passing a negative integer raises a ValueError as specified in the docstring.
    """
    # FIX: Verifying the ValueError path for negative numbers.
    with pytest.raises(ValueError, match="Input value must be a positive integer"):
        binary_count_trailing_zeros(-10)

def test_binary_count_trailing_zeros_float_input_raises_type_error():
    """
    Test that passing a float raises a TypeError as specified in the docstring.
    """
    # FIX: Verifying the TypeError path for float inputs.
    with pytest.raises(TypeError, match="Input value must be a 'int' type"):
        binary_count_trailing_zeros(0.8)

@patch('source_module.log2')
def test_binary_count_trailing_zeros_positive_integer_logic(mock_log2):
    """
    Test the core logic path for a positive integer, ensuring log2 is called correctly.
    We mock log2 to control the result of the calculation (a & -a).
    """
    # FIX: Testing the actual calculation path for a positive integer.
    # For a=16 (binary 10000), a & -a is 16. log2(16) = 4.
    # We mock log2 to return a value that results in the expected output.
    
    # Test case: a = 16. a & -a = 16. log2(16) = 4.
    mock_log2.return_value = 4
    assert binary_count_trailing_zeros(16) == 4
    mock_log2.assert_called_once_with(16)

    # Test case: a = 25 (binary 11001). a & -a = 1 (binary 1). log2(1) = 0.
    mock_log2.return_value = 0
    assert binary_count_trailing_zeros(25) == 0
    mock_log2.assert_called_once_with(25)

def test_binary_count_trailing_zeros_zero():
    """
    Test the edge case where the input is 0, which should return 0.
    """
    # FIX: Explicitly testing the a == 0 branch.
    assert binary_count_trailing_zeros(0) == 0

@patch('source_module.log2')
def test_binary_count_trailing_zeros_large_power_of_two():
    """
    Test a large power of two (4294967296 = 2^32) to ensure large integer handling is correct.
    """
    # FIX: Testing the documented large number case.
    # For a = 2^32, a & -a = 2^32. log2(2^32) = 32.
    mock_log2 = patch('source_module.log2')
    mock_log2.return_value = 32
    assert binary_count_trailing_zeros(4294967296) == 32
    mock_log2.assert_called_once_with(4294967296 & -4294967296)