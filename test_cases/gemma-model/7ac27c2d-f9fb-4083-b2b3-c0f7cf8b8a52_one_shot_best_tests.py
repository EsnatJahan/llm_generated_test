import pytest
from source_module import gray_code, gray_code_sequence_string

def test_gray_code_two_bits():
    """Tests gray_code for a bit count of 2, expecting the known sequence [0, 1, 3, 2]."""
    expected = [0, 1, 3, 2]
    assert gray_code(2) == expected

def test_gray_code_one_bit():
    """Tests gray_code for a bit count of 1, expecting the known sequence [0, 1]."""
    expected = [0, 1]
    assert gray_code(1) == expected

def test_gray_code_three_bits():
    """Tests gray_code for a bit count of 3, expecting the known sequence [0, 1, 3, 2, 6, 7, 5, 4]."""
    expected = [0, 1, 3, 2, 6, 7, 5, 4]
    assert gray_code(3) == expected

def test_gray_code_zero_bits():
    """Tests gray_code for a bit count of 0. Based on logic, this should result in an empty sequence or handle the base case."""
    # gray_code_sequence_string(0) returns ["0"]. int("0", 2) is 0.
    # The loop range(len(sequence)) will be range(1). sequence[0] becomes int("0", 2) = 0.
    expected = [0]
    assert gray_code(0) == expected

def test_gray_code_negative_input_raises_value_error():
    """Tests that gray_code raises a ValueError for negative bit counts."""
    with pytest.raises(ValueError, match="The given input must be positive"):
        gray_code(-1)

def test_gray_code_float_input_raises_type_error():
    """Tests that gray_code raises a TypeError for float inputs, as per doctest behavior."""
    with pytest.raises(TypeError):
        gray_code(10.6)

def test_gray_code_sequence_string_two_bits():
    """Tests gray_code_sequence_string for a bit count of 2, expecting ['00', '01', '11', '10']."""
    expected = ['00', '01', '11', '10']
    assert gray_code_sequence_string(2) == expected

def test_gray_code_sequence_string_one_bit():
    """Tests gray_code_sequence_string for a bit count of 1, expecting ['0', '1']."""
    expected = ['0', '1']
    assert gray_code_sequence_string(1) == expected

def test_gray_code_sequence_string_zero_bits():
    """Tests gray_code_sequence_string for a bit count of 0. Based on logic, this should return ['0']."""
    expected = ["0"]
    assert gray_code_sequence_string(0) == expected