import pytest
from source_module import fib_recursive, fib_list, fib_iter

def test_fib_recursive_base_cases():
    """Test fib_recursive for the base cases F(0) and F(1)."""
    assert fib_recursive(0) == 0
    assert fib_recursive(1) == 1

def test_fib_recursive_small_numbers():
    """Test fib_recursive for small positive integers."""
    # F(2) = F(1) + F(0) = 1 + 0 = 1
    assert fib_recursive(2) == 1
    # F(3) = F(2) + F(1) = 1 + 1 = 2
    assert fib_recursive(3) == 2
    # F(4) = F(3) + F(2) = 2 + 1 = 3
    assert fib_recursive(4) == 3
    # F(5) = F(4) + F(3) = 3 + 2 = 5
    assert fib_recursive(5) == 5

def test_fib_recursive_larger_number():
    """Test fib_recursive for a moderately larger number."""
    # F(10) = 55
    assert fib_recursive(10) == 55

def test_fib_recursive_precondition_negative_input():
    """Test that fib_recursive raises an AssertionError for negative input."""
    with pytest.raises(AssertionError, match='n must be a positive integer'):
        fib_recursive(-1)

def test_fib_list_base_cases():
    """Test fib_list for the base cases F(0) and F(1)."""
    # fib_list(0) should return [0] if we strictly follow the list indexing, 
    # but the function returns list_results[n].
    # For n=0, list_results=[0, 1], index 0 is 0.
    assert fib_list(0) == 0
    assert fib_list(1) == 1

def test_fib_list_small_numbers():
    """Test fib_list for small positive integers."""
    # F(2) = 1
    assert fib_list(2) == 1
    # F(3) = 2
    assert fib_list(3) == 2
    # F(4) = 3
    assert fib_list(4) == 3
    # F(5) = 5
    assert fib_list(5) == 5
    # F(10) = 55
    assert fib_list(10) == 55

def test_fib_list_larger_number():
    """Test fib_list for a larger number (F(10) = 55, F(20) = 6765)."""
    # F(15) = 610
    assert fib_list(15) == 610
    # F(20) = 6765
    assert fib_list(20) == 6765

def test_fib_list_precondition_negative_input():
    """Test that fib_list raises an AssertionError for negative input."""
    with pytest.raises(AssertionError, match='n must be a positive integer'):
        fib_list(-1)

def test_fib_iter_base_cases():
    """Test fib_iter for the base cases F(0) and F(1)."""
    assert fib_iter(0) == 0
    assert fib_iter(1) == 1

def test_fib_iter_small_numbers():
    """Test fib_iter for small positive integers."""
    # F(2) = 1
    assert fib_iter(2) == 1
    # F(3) = 2
    assert fib_iter(3) == 2
    # F(4) = 3
    assert fib_iter(4) == 3
    # F(5) = 5
    assert fib_iter(5) == 5
    # F(10) = 55
    assert fib_iter(10) == 55

def test_fib_iter_larger_number():
    """Test fib_iter for a larger number (F(10) = 55)."""
    # F(15) = 610