import pytest
from source_module import caesar_cipher

def test_caesar_cipher_positive_shift_normal_case():
    """Test caesar_cipher with a positive shift on lowercase letters."""
    # Original: abc -> shift 1 -> bcd
    assert caesar_cipher("abc", 1) == "bcd"

def test_caesar_cipher_positive_shift_wrap_around():
    """Test caesar_cipher where the shift wraps around the alphabet (z -> a)."""
    # Original: xyz -> shift 3 -> abc
    assert caesar_cipher("xyz", 3) == "abc"

def test_caesar_cipher_positive_shift_large_number():
    """Test caesar_cipher with a large shift number, ensuring modulo arithmetic works."""
    # Shift 29 is equivalent to shift 3 (29 % 26 = 3)
    # Original: a -> shift 29 -> d
    assert caesar_cipher("a", 29) == "d"

def test_caesar_cipher_empty_string():
    """Test caesar_cipher with an empty input string."""
    assert caesar_cipher("", 5) == ""

def test_caesar_cipher_no_shift():
    """Test caesar_cipher with a shift of 0, should return the original string."""
    assert caesar_cipher("hello", 0) == "hello"

def test_caesar_cipher_mixed_case_input():
    """Test caesar_cipher handling mixed case input (lowercase and uppercase)."""
    # Lowercase: abc -> shift 1 -> bcd
    # Uppercase: ABC -> shift 1 -> BCD
    assert caesar_cipher("abcABC", 1) == "bcdBCD"

def test_caesar_cipher_uppercase_wrap_around():
    """Test caesar_cipher where uppercase letters wrap around (Z -> A)."""
    # Original: XYZ -> shift 3 -> ABC
    assert caesar_cipher("XYZ", 3) == "ABC"

def test_caesar_cipher_uppercase_large_shift():
    """Test caesar_cipher with a large shift on uppercase letters."""
    # Shift 29 is equivalent to shift 3 (29 % 26 = 3)
    # Original: A -> shift 29 -> D
    assert caesar_cipher("A", 29) == "D"

def test_caesar_cipher_special_characters_preserved():
    """Test caesar_cipher ensures non-alphabetic characters are preserved."""
    # Original: a!b@c -> shift 1 -> b!c@d
    assert caesar_cipher("a!b@c", 1) == "b!c@d"

def test_caesar_cipher_shift_by_26():
    """Test caesar_cipher with a shift equal to 26, should return the original string."""
    assert caesar_cipher("abcdefghijklmnopqrstuvwxyz", 26) == "abcdefghijklmnopqrstuvwxyz"