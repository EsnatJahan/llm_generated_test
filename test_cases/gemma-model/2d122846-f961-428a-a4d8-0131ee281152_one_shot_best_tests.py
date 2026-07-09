import pytest
from source_module import harmonic_series

def test_harmonic_series_positive_integer():
    """Test harmonic_series with a positive integer input (n_term=5)."""
    expected = ['1', '1/2', '1/3', '1/4', '1/5']
    assert harmonic_series(5) == expected

def test_harmonic_series_float_integer_equivalent():
    """Test harmonic_series with a float input that is an integer (n_term=5.0)."""
    expected = ['1', '1/2', '1/3', '1/4', '1/5']
    assert harmonic_series(5.0) == expected

def test_harmonic_series_float_just_over_integer():
    """Test harmonic_series with a float slightly greater than an integer (n_term=5.1)."""
    expected = ['1', '1/2', '1/3', '1/4', '1/5']
    assert harmonic_series(5.1) == expected

def test_harmonic_series_one_term():
    """Test harmonic_series with n_term=1."""
    expected = ['1']
    assert harmonic_series(1) == expected

def test_harmonic_series_zero_input():
    """Test harmonic_series with n_term=0."""
    expected = []
    assert harmonic_series(0) == expected

def test_harmonic_series_negative_integer():
    """Test harmonic_series with a negative integer input (n_term=-5)."""
    expected = []
    assert harmonic_series(-5) == expected

def test_harmonic_series_empty_string_input():
    """Test harmonic_series with an empty string input."""
    expected = []
    assert harmonic_series("") == expected

def test_harmonic_series_large_number():
    """Test harmonic_series with a larger positive integer input."""
    # Test with n_term=3
    expected = ['1', '1/2', '1/3']
    assert harmonic_series(3) == expected

def test_harmonic_series_large_float_input():
    """Test harmonic_series with a large float input."""
    # Test with n_term=10.9 (should truncate to 10)
    expected = ['1', '1/2', '1/3', '1/4', '1/5', '1/6', '1/7', '1/8', '1/9', '1/10']
    assert harmonic_series(10.9) == expected