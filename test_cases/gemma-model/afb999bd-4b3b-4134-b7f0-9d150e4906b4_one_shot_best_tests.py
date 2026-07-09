import pytest
from source_module import twos_complement

def test_twos_complement_zero():
    """Test the two's complement representation of 0."""
    assert twos_complement(0) == '0b0'

def test_twos_complement_negative_one():
    """Test the two's complement representation of -1."""
    assert twos_complement(-1) == '0b11'

def test_twos_complement_negative_five():
    """Test the two's complement representation of -5."""
    assert twos_complement(-5) == '0b1011'

def test_twos_complement_negative_seventeen():
    """Test the two's complement representation of -17."""
    assert twos_complement(-17) == '0b101111'

def test_twos_complement_negative_two_oh_seven():
    """Test the two's complement representation of -207."""
    assert twos_complement(-207) == '0b100110001'

def test_twos_complement_positive_input_raises_value_error():
    """Test that a positive integer input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        twos_complement(1)
    assert "input must be a negative integer" in str(excinfo.value)

def test_twos_complement_larger_negative_number():
    """Test with a larger negative number to check logic robustness."""
    # For -10, abs(-10) = 10 (0b1010, length 4). 1 << 4 = 16.
    # 10 - 16 = -6. abs(-6) = 6 (0b110, length 3).
    # twos_complement_number = bin(6)[3:] = '110'
    # Padding: 3 - 3 = 0. Result: '1' + '' + '110' = '1110'
    # Expected: '0b1110'
    assert twos_complement(-10) == '0b1110'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import twos_complement

def test_twos_complement_edge_case_small_negative():
    """
    FIX: Testing a small negative number not explicitly covered by doctests to ensure general logic holds.
    -5 is covered, testing -2 is a good boundary check.
    """
    # Expected calculation for -2:
    # abs(-2) = 2. bin(2)[3:] is '10'. binary_number_length = 2.
    # 1 << 2 = 4.
    # abs(number) - (1 << binary_number_length) = 2 - 4 = -2.
    # bin(-2)[3:] is '10'.
    # twos_complement_number = '10'.
    # Since number < 0, prefix is '1' + '0' * (2 - 2) + '10' = '110'.
    # Result: '0b110'
    assert twos_complement(-2) == '0b110'

def test_twos_complement_boundary_case_largest_representable_negative():
    """
    FIX: Testing a larger negative number to ensure the bit manipulation logic scales correctly.
    Testing -17 is covered, testing a number near a power of 2 boundary might be useful.
    Let's test -16, which is a power of 2 minus 1.
    """
    # Expected calculation for -16:
    # abs(-16) = 16. bin(16)[3:] is '10000'. binary_number_length = 5.
    # 1 << 5 = 32.
    # abs(number) - (1 << binary_number_length) = 16 - 32 = -16.
    # bin(-16)[3:] is '10000'.
    # twos_complement_number = '10000'.
    # Since number < 0, prefix is '1' + '0' * (5 - 5) + '10000' = '110000'.
    # Result: '0b110000'
    assert twos_complement(-16) == '0b110000'

def test_twos_complement_larger_negative_number_from_doc():
    """
    FIX: Re-testing the complex case from the doctest to ensure the implementation matches the known correct value.
    -207 is covered, ensuring the logic handles longer binary strings correctly.
    """
    # Known correct value: '0b100110001'
    assert twos_complement(-207) == '0b100110001'

def test_twos_complement_positive_input_raises_value_error():
    """
    FIX: Testing the branch where number > 0, ensuring ValueError is raised as documented.
    This test confirms the error handling path.
    """
    with pytest.raises(ValueError) as excinfo:
        twos_complement(1)
    assert "input must be a negative integer" in str(excinfo.value)

def test_twos_complement_zero():
    """
    Skipping: This test is already passing and covers the zero case documented in doctests.
    """
    assert twos_complement(0) == '0b0'