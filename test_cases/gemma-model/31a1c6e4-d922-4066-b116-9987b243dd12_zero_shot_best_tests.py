import pytest
from source_module import caesar_cipher

def test_caesar_cipher_positive_shift_normal_case():
    """Test caesar_cipher with a positive shift on lowercase letters."""
    # Original: abcdefghijklmnopqrstuvwxyz
    # Shift +3: defghijklmnopqrstuvwxyzabc
    s = "abc"
    k = 3
    expected = "def"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_positive_shift_wrap_around():
    """Test caesar_cipher where the shift wraps around the alphabet (z -> a)."""
    # Original: z, a, b, c
    # Shift +3: c, d, e, f (Wait, the docstring implies w, x, y, z -> z, a, b, c for shift 3)
    # Let's test 'xyz' with k=3. x(23) -> 26%26 = 0 (a). y(24) -> 1 (b). z(25) -> 2 (c).
    s = "xyz"
    k = 3
    expected = "abc"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_large_shift():
    """Test caesar_cipher with a large shift that should wrap around multiple times."""
    s = "a"
    k = 29  # 29 % 26 = 3
    expected = "d"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_empty_string():
    """Test caesar_cipher with an empty input string."""
    s = ""
    k = 5
    expected = ""
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_mixed_case_input():
    """Test caesar_cipher handling mixed case input (lowercase and uppercase)."""
    # Lowercase 'a' + 1 -> 'b'
    # Uppercase 'A' + 1 -> 'B'
    s = "aB"
    k = 1
    expected = "bC"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_uppercase_shift_wrap_around():
    """Test caesar_cipher with an uppercase letter wrapping around."""
    # 'Z' + 3 should wrap to 'C'
    s = "Z"
    k = 3
    expected = "C"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_uppercase_shift_large():
    """Test caesar_cipher with a large shift on an uppercase letter."""
    # 'A' + 29 (29 % 26 = 3) should be 'D'
    s = "A"
    k = 29
    expected = "D"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_non_alphabetic_characters():
    """Test caesar_cipher ensuring non-alphabetic characters are preserved."""
    s = "a1b2c!"
    k = 3
    # a -> d, 1 -> 1, b -> e, 2 -> 2, c -> f, ! -> !
    expected = "d1e2f!"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_zero_shift():
    """Test caesar_cipher with a shift of zero."""
    s = "hello"
    k = 0
    expected = "hello"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_shift_equals_alphabet_size():
    """Test caesar_cipher where shift k equals 26 (should result in no change)."""
    s = "abc"
    k = 26
    expected = "abc"
    assert caesar_cipher(s, k) == expected

def test_caesar_cipher_long_string():
    """Test caesar_cipher with a longer string."""
    s = "abcdefghijklmnopqrstuvwxyz"
    k = 3
    expected = "defghijklmnopqrstuvwxyzabc"
    assert caesar_cipher(s, k) == expected