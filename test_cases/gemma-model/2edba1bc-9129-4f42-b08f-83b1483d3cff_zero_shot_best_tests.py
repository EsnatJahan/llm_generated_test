import pytest
from source_module import is_even

def test_is_even_returns_false_for_odd_numbers_from_doctests():
    """Tests is_even with specific odd numbers provided in the doctests."""
    assert is_even(1) is False
    assert is_even(9) is False
    assert is_even(15) is False
    assert is_even(101) is False

def test_is_even_returns_true_for_even_numbers_from_doctests():
    """Tests is_even with specific even numbers provided in the doctests."""
    assert is_even(4) is True
    assert is_even(40) is True
    assert is_even(100) is True

def test_is_even_handles_zero():
    """Tests the behavior of is_even with the input 0 (which is even)."""
    assert is_even(0) is True

def test_is_even_handles_negative_even_numbers():
    """Tests is_even with negative even numbers."""
    assert is_even(-2) is True
    assert is_even(-10) is True

def test_is_even_handles_negative_odd_numbers():
    """Tests is_even with negative odd numbers."""
    assert is_even(-1) is False
    assert is_even(-9) is False

def test_is_even_handles_large_even_number():
    """Tests is_even with a larger positive even number."""
    assert is_even(1000000) is True

def test_is_even_handles_large_odd_number():
    """Tests is_even with a larger positive odd number."""
    assert is_even(1000001) is False

def test_is_even_handles_boundary_case_one():
    """Tests the boundary case of 1 (odd)."""
    assert is_even(1) is False

def test_is_even_handles_boundary_case_two():
    """Tests the boundary case of 2 (even)."""
    assert is_even(2) is True