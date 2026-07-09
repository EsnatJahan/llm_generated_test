import pytest
from source_module import is_even


def test_is_even_known_true_cases():
    """Tests is_even with known even numbers."""
    assert is_even(4) is True
    assert is_even(40) is True
    assert is_even(100) is True

def test_is_even_known_false_cases():
    """Tests is_even with known odd numbers."""
    assert is_even(1) is False
    assert is_even(9) is False
    assert is_even(15) is False
    assert is_even(101) is False

def test_is_even_boundary_even():
    """Tests is_even with zero, which is even."""
    assert is_even(0) is True

def test_is_even_boundary_odd():
    """Tests is_even with the smallest positive odd number."""
    assert is_even(3) is False

def test_is_even_large_even():
    """Tests is_even with a larger even number."""
    assert is_even(1000000) is True

def test_is_even_large_odd():
    """Tests is_even with a larger odd number."""
    assert is_even(999999) is False