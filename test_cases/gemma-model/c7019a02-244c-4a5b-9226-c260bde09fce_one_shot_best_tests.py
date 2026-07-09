import pytest
from source_module import int_to_base, base_to_int
import string

def test_int_to_base_zero():
    """Test int_to_base when the input number is 0."""
    assert int_to_base(0, 2) == '0'
    assert int_to_base(0, 10) == '0'

def test_int_to_base_positive_base10():
    """Test int_to_base for a positive integer in base 10."""
    # 10 in base 10 is '1010' in base 2
    assert int_to_base(10, 2) == '1010'

def test_int_to_base_positive_base2():
    """Test int_to_base for a positive integer in base 2."""
    # 5 in base 2 is '101'
    assert int_to_base(5, 2) == '101'

def test_int_to_base_positive_base16():
    """Test int_to_base for a positive integer in base 16 (hexadecimal)."""
    # 'F' is 15 in decimal. 15 in base 16 is 'F'
    assert int_to_base(15, 16) == 'F'
    # 255 in base 16 is 'FF'
    assert int_to_base(255, 16) == 'FF'

def test_int_to_base_negative():
    """Test int_to_base for a negative integer."""
    # -10 in base 2 should be '-' followed by the binary representation of 10 (which is 1010) reversed, then negated.
    # The code logic reverses the positive result and prepends '-', so -10 (1010) -> '-0101' reversed -> '-1010'
    assert int_to_base(-10, 2) == '-1010'

def test_base_to_int_base10():
    """Test base_to_int when converting a string from base 10."""
    assert base_to_int('123', 10) == 123
    assert base_to_int('0', 10) == 0

def test_base_to_int_base2():
    """Test base_to_int when converting a string from base 2."""
    # '101' in base 2 is 5 in base 10
    assert base_to_int('101', 2) == 5
    # '1111' in base 2 is 15 in base 10
    assert base_to_int('1111', 2) == 15

def test_base_to_int_base16():
    """Test base_to_int when converting a string from base 16 (hexadecimal)."""
    # 'F' in base 16 is 15 in base 10
    assert base_to_int('F', 16) == 15
    # 'FF' in base 16 is 255 in base 10
    assert base_to_int('FF', 16) == 255
    # '1A' in base 16 (1*16 + 10) = 26
    assert base_to_int('1A', 16) == 26

def test_base_to_int_large_number():
    """Test base_to_int with a larger number in base 16."""
    # '100' in base 16 is 256 in base 10
    assert base_to_int('100', 16) == 256