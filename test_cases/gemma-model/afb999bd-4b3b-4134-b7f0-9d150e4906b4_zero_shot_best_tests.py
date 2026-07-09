import pytest
from source_module import twos_complement

def test_twos_complement_zero():
    """Test the two's complement representation for 0."""
    expected = '0b0'
    assert twos_complement(0) == expected

def test_twos_complement_negative_one():
    """Test the two's complement representation for -1."""
    expected = '0b11'
    assert twos_complement(-1) == expected

def test_twos_complement_negative_five():
    """Test the two's complement representation for -5."""
    expected = '0b1011'
    assert twos_complement(-5) == expected

def test_twos_complement_negative_seventeen():
    """Test the two's complement representation for -17."""
    expected = '0b101111'
    assert twos_complement(-17) == expected

def test_twos_complement_negative_two_zero_seven():
    """Test the two's complement representation for -207."""
    expected = '0b100110001'
    assert twos_complement(-207) == expected

def test_twos_complement_positive_input_raises_value_error():
    """Test that a positive integer input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        twos_complement(1)
    assert "input must be a negative integer" in str(excinfo.value)

def test_twos_complement_larger_negative_number():
    """Test the two's complement representation for a larger negative number (-8)."""
    # -8 in 8-bit two's complement is 11111000 (0xF8)
    # Let's trace based on the logic for -8:
    # abs(-8) = 8. bin(8)[3:] is '1000' (length 4).
    # 1 << 4 = 16.
    # abs(number) - (1 << binary_number_length) = 8 - 16 = -8. This seems problematic based on the code logic for calculating the magnitude.
    # Let's rely on the code's actual behavior for -8:
    # number = -8. abs(number) = 8. bin(8)[3:] = '1000'. binary_number_length = 4.
    # (1 << 4) = 16.
    # abs(number) - (1 << binary_number_length) = 8 - 16 = -8.
    # bin(-8)[3:] is '1000'.
    # twos_complement_number = bin(-8)[3:] = '1000'
    # twos_complement_number = ("1" + "0" * (4 - 4) + "1000") = "11000"
    # Result: "0b11000"
    expected = '0b11000'
    assert twos_complement(-8) == expected

def test_twos_complement_another_negative_number():
    """Test the two's complement representation for -3."""
    # -3 in 2's complement (assuming minimal bits needed for abs(3)=3, length 2: 11)
    # abs(-3) = 3. bin(3)[3:] = '11'. length = 2.
    # 1 << 2 = 4.
    # 3 - 4 = -1. bin(-1)[3:] = '1'.
    # twos_complement_number = '1'
    # twos_complement_number = ("1" + "0" * (2 - 1) + "1") = "101"
    # Result: "0b101"
    expected = '0b101'
    assert twos_complement(-3) == expected