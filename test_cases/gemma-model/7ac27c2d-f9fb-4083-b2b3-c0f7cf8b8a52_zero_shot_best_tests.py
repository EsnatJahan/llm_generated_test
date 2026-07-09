import pytest
from source_module import gray_code, gray_code_sequence_string

def test_gray_code_two_bits():
    """Tests gray_code for bit_count = 2, expecting the known sequence [0, 1, 3, 2]."""
    expected = [0, 1, 3, 2]
    assert gray_code(2) == expected

def test_gray_code_one_bit():
    """Tests gray_code for bit_count = 1, expecting the known sequence [0, 1]."""
    expected = [0, 1]
    assert gray_code(1) == expected

def test_gray_code_three_bits():
    """Tests gray_code for bit_count = 3, expecting the known sequence [0, 1, 3, 2, 6, 7, 5, 4]."""
    expected = [0, 1, 3, 2, 6, 7, 5, 4]
    assert gray_code(3) == expected

def test_gray_code_zero_bits():
    """Tests gray_code for bit_count = 0. Based on logic, this should return a sequence of length 2^0 = 1."""
    # gray_code_sequence_string(0) returns ["0"]. int("0", 2) is 0.
    expected = [0]
    assert gray_code(0) == expected

def test_gray_code_negative_input_raises_value_error():
    """Tests that gray_code raises a ValueError for negative input."""
    with pytest.raises(ValueError, match="The given input must be positive"):
        gray_code(-1)

def test_gray_code_float_input_raises_type_error():
    """Tests that gray_code raises a TypeError for float input (as per doctest inference)."""
    # The implementation relies on bit_count < 0 check, but float input will cause issues later.
    # The doctest suggests TypeError for 10.6.
    with pytest.raises(TypeError):
        gray_code(10.6)

def test_gray_code_sequence_string_two_bits():
    """Tests gray_code_sequence_string for bit_count = 2, expecting ['00', '01', '11', '10']."""
    expected = ['00', '01', '11', '10']
    assert gray_code_sequence_string(2) == expected

def test_gray_code_sequence_string_one_bit():
    """Tests gray_code_sequence_string for bit_count = 1, expecting ['0', '1']."""
    expected = ['0', '1']
    assert gray_code_sequence_string(1) == expected

def test_gray_code_sequence_string_zero_bits():
    """Tests gray_code_sequence_string for bit_count = 0, expecting ['0']."""
    expected = ["0"]
    assert gray_code_sequence_string(0) == expected