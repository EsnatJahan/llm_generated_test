from collections.abc import Generator
import math
from timeit import timeit
import pytest
from source_module import slow_primes, primes, fast_primes, benchmark

def test_slow_primes_zero_and_negative_input():
    """Test slow_primes with zero and negative inputs, expecting an empty generator."""
    assert list(slow_primes(0)) == []
    assert list(slow_primes(-1)) == []
    assert list(slow_primes(-10)) == []

def test_slow_primes_small_input():
    """Test slow_primes for a small positive input (max_n=11)."""
    expected = [2, 3, 5, 7, 11]
    assert list(slow_primes(11)) == expected

def test_slow_primes_medium_input():
    """Test slow_primes for a medium input (max_n=33)."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    assert list(slow_primes(33)) == expected

def test_slow_primes_boundary_case_1000():
    """Test slow_primes for a larger input (max_n=1000) to check the last element."""
    # Based on documentation: list(slow_primes(1000))[-1] == 997
    result = list(slow_primes(1000))
    assert result[-1] == 997

def test_primes_zero_and_negative_input():
    """Test primes function with zero and negative inputs, expecting an empty generator."""
    assert list(primes(0)) == []
    assert list(primes(-1)) == []
    assert list(primes(-10)) == []

def test_primes_small_input():
    """Test primes function for a small positive input (max_n=11)."""
    expected = [2, 3, 5, 7, 11]
    assert list(primes(11)) == expected

def test_primes_medium_input():
    """Test primes function for a medium input (max_n=33)."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    assert list(primes(33)) == expected

def test_primes_boundary_case_1000():
    """Test primes function for a larger input (max_n=1000) to check the last element."""
    # Based on documentation: list(primes(1000))[-1] == 997
    result = list(primes(1000))
    assert result[-1] == 997

def test_fast_primes_zero_and_negative_input():
    """Test fast_primes function with zero and negative inputs, expecting an empty generator."""
    assert list(fast_primes(0)) == []
    assert list(fast_primes(-1)) == []
    assert list(fast_primes(-10)) == []

def test_fast_primes_small_input():
    """Test fast_primes for a small positive input (max_n=11)."""
    expected = [2, 3, 5, 7, 11]
    assert list(fast_primes(11)) == expected

def test_fast_primes_medium_input():
    """Test fast_primes for a medium input (max_n=33)."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    assert list(fast_primes(33)) == expected

def test_fast_primes_boundary_case_1000():
    """Test fast_primes for a larger input (max_n=1000) to check the last element."""
    # Based on documentation: list(fast_primes(1000))[-1] == 997
    result = list(fast_primes(1000))
    assert result[-1] == 997

def test_fast_primes_edge_case_max_n_is_2():
    """Test fast_primes for the boundary case where max_n is 2."""

# --- New tests from Iteration 2 ---
from collections.abc import Generator
import math
from timeit import timeit
import pytest
from unittest.mock import patch
from source_module import slow_primes, primes, fast_primes

def test_slow_primes_edge_cases_and_boundaries():
    """
    Test slow_primes with zero, negative, and boundary inputs based on doctests.
    This covers the initial checks for max_n <= 1.
    """
    # FIX: Explicitly test the documented edge cases for slow_primes.
    assert list(slow_primes(0)) == []
    assert list(slow_primes(-1)) == []
    assert list(slow_primes(-10)) == []

def test_slow_primes_small_input():
    """
    Test slow_primes with a small positive input (11) to check basic functionality.
    """
    # FIX: Test a small, known case to ensure the generator yields correct primes up to 11.
    expected = [2, 3, 5, 7, 11]
    assert list(slow_primes(11)) == expected

def test_slow_primes_medium_input():
    """
    Test slow_primes with a medium input (33) to check a larger set of primes.
    """
    # FIX: Test a medium case to ensure the generator yields correct primes up to 33.
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    assert list(slow_primes(33)) == expected

def test_slow_primes_large_input_last_prime():
    """
    Test slow_primes with a large input (1000) and verify the last element, as specified in the docstring.
    """
    # FIX: Test the large boundary case to ensure the last prime (997) is correctly yielded.
    result_generator = slow_primes(1000)
    # We consume the generator to check the last element.
    primes_list = list(result_generator)
    assert primes_list[-1] == 997

def test_primes_edge_cases_and_boundaries():
    """
    Test primes function with zero, negative, and boundary inputs based on doctests.
    This covers the initial checks for max_n <= 1.
    """
    # FIX: Explicitly test the documented edge cases for primes.
    assert list(primes(0)) == []
    assert list(primes(-1)) == []
    assert list(primes(-10)) == []

def test_primes_small_input():
    """
    Test primes function with a small positive input (11) to check basic functionality.
    """
    # FIX: Test a small, known case to ensure the generator yields correct primes up to 11.
    expected = [2, 3, 5, 7, 11]
    assert list(primes(11)) == expected

def test_primes_medium_input():
    """
    Test primes function with a medium input (33) to check a larger set of primes.
    """
    # FIX: Test a medium case to ensure the generator yields correct primes up to 33.
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    assert list(primes(33)) == expected

def test_primes_large_input_last_prime():
    """
    Test primes function with a large input (1000) and verify the last element, as specified in the docstring.
    """
    # FIX: Test the large boundary case to ensure the last prime (997) is correctly yielded.
    result_generator = primes(1000)
    # We consume the generator to check the last element.
    primes_list = list(result_generator)
    assert primes_list[-1] == 997

def test_fast_primes_edge_cases_and_boundaries():
    """
    Test fast_primes function with zero, negative, and boundary inputs based on doctests.
    This covers the initial checks for max_n <= 1.
    """
    # FIX: Explicitly test the documented edge cases for fast_primes.
    assert list(fast_primes(0)) == []
    assert list(fast_primes(-1)) == []