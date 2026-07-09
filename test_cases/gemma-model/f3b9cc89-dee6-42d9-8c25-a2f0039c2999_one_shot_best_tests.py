from collections.abc import Generator
import math
from timeit import timeit
import pytest
from source_module import slow_primes, primes, fast_primes, benchmark

def test_slow_primes_zero_limit():
    """Test slow_primes with a limit of 0, expecting an empty list."""
    assert list(slow_primes(0)) == []

def test_slow_primes_negative_limit():
    """Test slow_primes with negative limits, expecting an empty list."""
    assert list(slow_primes(-1)) == []
    assert list(slow_primes(-10)) == []

def test_slow_primes_small_limit():
    """Test slow_primes for a small positive limit (11)."""
    expected = [2, 3, 5, 7, 11]
    assert list(slow_primes(11)) == expected

def test_slow_primes_medium_limit():
    """Test slow_primes for a medium limit (25)."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert list(slow_primes(25)) == expected

def test_slow_primes_larger_limit_last_element():
    """Test slow_primes for a larger limit (1000) and check the last element."""
    result = list(slow_primes(1000))
    assert result[-1] == 997

def test_slow_primes_boundary_case_just_above_prime():
    """Test slow_primes for a limit just above a prime (e.g., 12)."""
    expected = [2, 3, 5, 7, 11]
    assert list(slow_primes(12)) == expected

def test_slow_primes_boundary_case_just_below_prime():
    """Test slow_primes for a limit just below a prime (e.g., 10)."""
    expected = [2, 3, 5, 7]
    assert list(slow_primes(10)) == expected

def test_primes_zero_limit():
    """Test primes generator with a limit of 0, expecting an empty list."""
    assert list(primes(0)) == []

def test_primes_negative_limit():
    """Test primes generator with negative limits, expecting an empty list."""
    assert list(primes(-1)) == []
    assert list(primes(-10)) == []

def test_primes_small_limit():
    """Test primes generator for a small limit (11)."""
    expected = [2, 3, 5, 7, 11]
    assert list(primes(11)) == expected

def test_primes_medium_limit():
    """Test primes generator for a medium limit (25)."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert list(primes(25)) == expected

def test_primes_larger_limit_last_element():
    """Test primes generator for a larger limit (1000) and check the last element."""
    result = list(primes(1000))
    assert result[-1] == 997

def test_fast_primes_zero_limit():
    """Test fast_primes generator with a limit of 0, expecting an empty list."""
    assert list(fast_primes(0)) == []

def test_fast_primes_negative_limit():
    """Test fast_primes generator with negative limits, expecting an empty list."""
    assert list(fast_primes(-1)) == []
    assert list(fast_primes(-10)) == []

def test_fast_primes_small_limit():
    """Test fast_primes for a small limit (11)."""
    expected = [2, 3, 5, 7, 11]
    assert list(fast_primes(11)) == expected

def test_fast_primes_medium_limit():
    """Test fast_primes for a medium limit (25)."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert list(fast_primes(25)) == expected

# --- New tests from Iteration 2 ---
from collections.abc import Generator
import math
from timeit import timeit
import pytest
from unittest.mock import patch
from source_module import slow_primes, primes, fast_primes

def test_slow_primes_edge_case_one():
    """
    FIX: Testing the boundary case where max_n is 1. Should yield nothing as 1 is not prime.
    This covers the logic path where range(1, 2) is generated, and the loop condition n > 1 filters it out.
    """
    result = list(slow_primes(1))
    assert result == []

def test_slow_primes_boundary_case_two():
    """
    FIX: Testing the boundary case where max_n is 2. Should yield [2].
    This ensures the loop correctly identifies 2 as prime.
    """
    result = list(slow_primes(2))
    assert result == [2]

def test_slow_primes_boundary_case_three():
    """
    FIX: Testing the boundary case where max_n is 3. Should yield [2, 3].
    This checks the first successful yield after 2.
    """
    result = list(slow_primes(3))
    assert result == [2, 3]

def test_primes_edge_case_one():
    """
    FIX: Testing the boundary case where max_n is 1. Should yield nothing.
    This ensures the generator handles the range correctly.
    """
    result = list(primes(1))
    assert result == []

def test_primes_boundary_case_two():
    """
    FIX: Testing the boundary case where max_n is 2. Should yield [2].
    This checks the logic for the smallest prime.
    """
    result = list(primes(2))
    assert result == [2]

def test_primes_boundary_case_three():
    """
    FIX: Testing the boundary case where max_n is 3. Should yield [2, 3].
    This checks the logic for the second prime.
    """
    result = list(primes(3))
    assert result == [2, 3]

def test_fast_primes_edge_case_one():
    """
    FIX: Testing the boundary case where max_n is 1. Should yield nothing.
    This ensures the initial check for max_n > 2 does not interfere with small inputs.
    """
    result = list(fast_primes(1))
    assert result == []

def test_fast_primes_boundary_case_two():
    """
    FIX: Testing the boundary case where max_n is 2. Should yield [2].
    This specifically tests the `if max_n > 2: yield 2` logic path.
    """
    result = list(fast_primes(2))
    assert result == [2]

def test_fast_primes_boundary_case_three():
    """
    FIX: Testing the boundary case where max_n is 3. Should yield [2, 3].
    This checks the main loop execution path for the next prime.
    """
    result = list(fast_primes(3))
    assert result == [2, 3]

def test_fast_primes_large_number_check():
    """
    FIX: Testing a slightly larger number to ensure the sqrt optimization and step=2 logic works correctly.
    We check up to 10. Primes should be [2, 3, 5, 7].
    """
    result = list(fast_primes(10))
    assert result == [2, 3, 5, 7]

def test_slow_primes_large_number_check():
    """
    FIX: Testing a larger number (e.g., 10) for slow_primes to ensure correctness beyond small examples.
    Primes up to 10 are [2, 3, 5, 7].
    """
    result = list(slow_primes(10))
    assert result == [2, 3, 5, 7]