import pytest
from source_module import fib_recursive, fib_list, fib_iter

def test_fib_recursive_base_cases():
    """Tests the base cases for fib_recursive (n=0 and n=1)."""
    assert fib_recursive(0) == 0
    assert fib_recursive(1) == 1

def test_fib_recursive_small_numbers():
    """Tests fib_recursive for small positive integers."""
    # F(2) = F(1) + F(0) = 1 + 0 = 1
    assert fib_recursive(2) == 1
    # F(3) = F(2) + F(1) = 1 + 1 = 2
    assert fib_recursive(3) == 2
    # F(4) = F(3) + F(2) = 2 + 1 = 3
    assert fib_recursive(4) == 3
    # F(5) = F(4) + F(3) = 3 + 2 = 5
    assert fib_recursive(5) == 5

def test_fib_recursive_larger_number():
    """Tests fib_recursive for a moderately larger number."""
    # F(10) = 55
    assert fib_recursive(10) == 55

def test_fib_recursive_precondition_failure():
    """Tests that fib_recursive raises an AssertionError for negative input."""
    with pytest.raises(AssertionError, match='n must be a positive integer'):
        fib_recursive(-1)

def test_fib_list_base_cases():
    """Tests the base cases for fib_list (n=0 and n=1)."""
    # fib_list returns the list, we check the nth element
    assert fib_list(0) == 0
    assert fib_list(1) == 1

def test_fib_list_small_numbers():
    """Tests fib_list for small positive integers."""
    # F(2) = 1
    assert fib_list(2) == 1
    # F(3) = 2
    assert fib_list(3) == 2
    # F(5) = 5
    assert fib_list(5) == 5
    # F(8) = 21
    assert fib_list(8) == 21

def test_fib_list_larger_number():
    """Tests fib_list for a larger number."""
    # F(10) = 55
    assert fib_list(10) == 55

def test_fib_list_large_number_check():
    """Tests fib_list for a larger number to ensure correctness."""
    # F(15) = 610
    assert fib_list(15) == 610

def test_fib_list_precondition_failure():
    """Tests that fib_list raises an AssertionError for negative input."""
    with pytest.raises(AssertionError, match='n must be a positive integer'):
        fib_list(-1)

def test_fib_iter_base_cases():
    """Tests the base cases for fib_iter (n=0 and n=1)."""
    assert fib_iter(0) == 0
    assert fib_iter(1) == 1

def test_fib_iter_small_numbers():
    """Tests fib_iter for small positive integers."""
    # F(2) = 1
    assert fib_iter(2) == 1
    # F(3) = 2
    assert fib_iter(3) == 2
    # F(5) = 5
    assert fib_iter(5) == 5
    # F(8) = 21
    assert fib_iter(8) == 21

def test_fib_iter_larger_number():
    """Tests fib_iter for a larger number."""
    # F(10) = 55
    assert fib_iter(10) == 55

def test_fib_iter_large_number_check():
    """Tests fib_iter for a larger number to ensure correctness."""
    # F(15) = 610
    assert fib_iter(15) == 610

def test_fib_iter_precondition_failure():
    """Tests that fib_iter raises an AssertionError for negative input."""