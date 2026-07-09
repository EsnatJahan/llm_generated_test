import pytest
from source_module import is_int_palindrome

def test_is_int_palindrome_negative_number():
    """Test case for a negative number, which should return False."""
    assert is_int_palindrome(-121) is False

def test_is_int_palindrome_zero():
    """Test case for zero, which should return True according to doctest."""
    assert is_int_palindrome(0) is True

def test_is_int_palindrome_single_digit():
    """Test case for a single-digit number (e.g., 5), which is a palindrome."""
    assert is_int_palindrome(5) is True

def test_is_int_palindrome_two_digits_non_palindrome():
    """Test case for a two-digit number that is not a palindrome (e.g., 10)."""
    assert is_int_palindrome(10) is False

def test_is_int_palindrome_two_digits_palindrome():
    """Test case for a two-digit number that is a palindrome (e.g., 11)."""
    assert is_int_palindrome(11) is True

def test_is_int_palindrome_three_digits_palindrome():
    """Test case for a three-digit palindrome (e.g., 101)."""
    assert is_int_palindrome(101) is True

def test_is_int_palindrome_three_digits_non_palindrome():
    """Test case for a three-digit number that is not a palindrome (e.g., 120)."""
    assert is_int_palindrome(120) is False

def test_is_int_palindrome_larger_palindrome():
    """Test case for a larger palindrome number (e.g., 121)."""
    assert is_int_palindrome(121) is True

def test_is_int_palindrome_larger_non_palindrome():
    """Test case for a larger non-palindrome number (e.g., 123)."""
    assert is_int_palindrome(123) is False

def test_is_int_palindrome_large_palindrome_with_zero_middle():
    """Test case for a larger palindrome with a zero in the middle (e.g., 1001)."""
    assert is_int_palindrome(1001) is True