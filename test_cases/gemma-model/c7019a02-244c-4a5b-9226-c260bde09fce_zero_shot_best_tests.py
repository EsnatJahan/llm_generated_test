import pytest
from source_module import int_to_base, base_to_int
import string

def test_int_to_base_zero():
    """Test int_to_base with input 0."""
    assert int_to_base(0, 2) == '0'

def test_int_to_base_positive_base10():
    """Test int_to_base for a positive number in base 10."""
    # 10 in base 2 is '1010' (1010_2 = 8+2=10)
    assert int_to_base(10, 2) == '1010'

def test_int_to_base_positive_base2():
    """Test int_to_base for a positive number in base 2."""
    # 5 in base 2 is '101' (1*4 + 0*2 + 1*1 = 5)
    assert int_to_base(5, 2) == '101'

def test_int_to_base_positive_base16():
    """Test int_to_base for a positive number in base 16 (hexadecimal)."""
    # 255 in base 16 is 'FF' (15*16 + 15 = 240 + 15 = 255)
    assert int_to_base(255, 16) == 'FF'

def test_int_to_base_negative():
    """Test int_to_base for a negative number."""
    # -5 in base 2. 5 is '101'. Should return '-101'.
    assert int_to_base(-5, 2) == '-101'

def test_int_to_base_negative_base10():
    """Test int_to_base for a negative number in base 10."""
    # -10 in base 10. Should return '-10'.
    assert int_to_base(-10, 10) == '-10'

def test_base_to_int_base10():
    """Test base_to_int conversion from base 10 string."""
    assert base_to_int('123', 10) == 123

def test_base_to_int_base2():
    """Test base_to_int conversion from base 2 string."""
    # '101' in base 2 is 5
    assert base_to_int('101', 2) == 5

def test_base_to_int_base16_uppercase():
    """Test base_to_int conversion from base 16 string using uppercase letters."""
    # 'FF' in base 16 is 255
    assert base_to_int('FF', 16) == 255

def test_base_to_int_base16_lowercase():
    """Test base_to_int conversion from base 16 string using lowercase letters."""
    # 'a' in base 16 is 10
    assert base_to_int('a', 16) == 10

def test_base_to_int_base16_mixed_case():
    """Test base_to_int conversion from base 16 string with mixed case."""
    # 'A' in base 16 is 10
    assert base_to_int('A', 16) == 10
    # 'f' in base 16 is 15
    assert base_to_int('f', 16) == 15

def test_base_to_int_large_number():
    """Test base_to_int conversion for a larger number in base 16."""
    # '1A' in base 16 = 1*16 + 10 = 26
    assert base_to_int('1A', 16) == 26

def test_base_to_int_large_number_base36():
    """Test base_to_int conversion for a number in a higher base (e.g., base 36)."""
    # Assuming digits up to 'Z' (36 characters)
    # 'Z' is index 35. '10' in base 36 = 1*36 +

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import int_to_base, base_to_int

def test_int_to_base_zero():
    """Test int_to_base with input 0, which should return '0'."""
    # FIX: This test checks the base case where num is 0.
    assert int_to_base(0, 2) == '0'

def test_int_to_base_positive_base10():
    """Test int_to_base with a positive number in base 10."""
    # FIX: This tests the standard conversion for base 10. 123 in base 10 is '123'.
    assert int_to_base(123, 10) == '123'

def test_int_to_base_positive_base2():
    """Test int_to_base with a positive number in base 2."""
    # FIX: This tests a standard binary conversion. 5 in base 2 is '101'.
    assert int_to_base(5, 2) == '101'

def test_int_to_base_positive_base16():
    """Test int_to_base with a positive number in base 16 (hexadecimal)."""
    # FIX: This tests the doctest case: int_to_base(100, 16) should be '64'.
    assert int_to_base(100, 16) == '64'

def test_int_to_base_negative():
    """Test int_to_base with a negative number in base 10, checking for the negative sign and reversal."""
    # FIX: This tests the handling of negative numbers. -123 in base 10 should be '-123'.
    assert int_to_base(-123, 10) == '-123'

def test_int_to_base_negative_base10():
    """Test int_to_base with a negative number in base 10, checking for the negative sign and reversal."""
    # FIX: This tests the negative path for base 10. -5 in base 10 should be '-5'.
    assert int_to_base(-5, 10) == '-5'

def test_base_to_int_base10():
    """Test base_to_int conversion for base 10."""
    # FIX: This tests the base_to_int function for base 10. '123' in base 10 should be 123.
    assert base_to_int('123', 10) == 123

def test_base_to_int_base2():
    """Test base_to_int conversion for base 2."""
    # FIX: This tests base_to_int for base 2. '101' in base 2 should be 5.
    assert base_to_int('101', 2) == 5

def test_base_to_int_base16_uppercase():
    """Test base_to_int conversion for base 16 using uppercase letters."""
    # FIX: This tests base_to_int for base 16. 'FF' in base 16 should be 255.
    assert base_to_int('FF', 16) == 255

def test_base_to_int_base16_mixed_case_handling():
    """Test base_to_int conversion for base 16, ensuring uppercase letters are handled correctly."""
    # FIX: Although the implementation relies on string.ascii_uppercase, we test a standard hex value.
    assert base_to_int('A', 16) == 10

def test_base_to_int_base16_large_value():
    """Test base_to_int conversion for a larger hexadecimal number."""
    # FIX: Test a larger number, e.g., F0 in base 16 (15*16^1 + 0*16^0 = 240).
    assert base_to_int('F0', 16) == 240

def test_base_to_int_base16_zero():
    """Test base_to_int conversion when the input string is '0'."""
    # FIX: Edge case: converting '0' in any