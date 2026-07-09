import pytest
from source_module import harmonic_series

def test_harmonic_series_positive_integer():
    """Test harmonic_series with a positive integer input (n=5)."""
    expected = ['1', '1/2', '1/3', '1/4', '1/5']
    assert harmonic_series(5) == expected

def test_harmonic_series_float_integer_like():
    """Test harmonic_series with a float input that is an integer (n=5.0)."""
    expected = ['1', '1/2', '1/3', '1/4', '1/5']
    assert harmonic_series(5.0) == expected

def test_harmonic_series_float_just_over_integer():
    """Test harmonic_series with a float input slightly greater than an integer (n=5.1)."""
    expected = ['1', '1/2', '1/3', '1/4', '1/5']
    assert harmonic_series(5.1) == expected

def test_harmonic_series_one():
    """Test harmonic_series with input n=1."""
    expected = ['1']
    assert harmonic_series(1) == expected

def test_harmonic_series_zero():
    """Test harmonic_series with input n=0."""
    expected = []
    assert harmonic_series(0) == expected

def test_harmonic_series_negative_integer():
    """Test harmonic_series with a negative integer input (n=-5)."""
    expected = []
    assert harmonic_series(-5) == expected

def test_harmonic_series_empty_string():
    """Test harmonic_series with an empty string input."""
    expected = []
    assert harmonic_series("") == expected

def test_harmonic_series_zero_float():
    """Test harmonic_series with input n=0.0."""
    expected = []
    assert harmonic_series(0.0) == expected

def test_harmonic_series_large_number():
    """Test harmonic_series with a larger positive integer input (n=3)."""
    # Expected for n=3: ['1', '1/2', '1/3']
    expected = ['1', '1/2', '1/3']
    assert harmonic_series(3) == expected

def test_harmonic_series_boundary_case_just_under_integer():
    """Test harmonic_series with a float input just under an integer (n=4.9)."""
    # Based on implementation: int(4.9) is 4. Should return series up to 1/4.
    expected = ['1', '1/2', '1/3', '1/4']
    assert harmonic_series(4.9) == expected

def test_harmonic_series_non_integer_float():
    """Test harmonic_series with a non-integer float input (n=3.9)."""
    # Based on implementation: int(3.9) is 3. Should return series up to 1/3.
    expected = ['1', '1/2', '1/3']
    assert harmonic_series(3.9) == expected