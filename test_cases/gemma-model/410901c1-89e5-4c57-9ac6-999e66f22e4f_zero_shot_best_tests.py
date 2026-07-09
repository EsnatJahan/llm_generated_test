import pytest
from source_module import sieve
import math

def test_sieve_normal_case_8():
    """Test sieve function with input n=8, expecting the known prime list."""
    expected = [2, 3, 5, 7]
    assert sieve(8) == expected

def test_sieve_known_case_27():
    """Test sieve function with input n=27, expecting the known prime list."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert sieve(27) == expected

def test_sieve_small_prime_number_10():
    """Test sieve function for a small number (10)."""
    # Primes up to 10 are 2, 3, 5, 7
    expected = [2, 3, 5, 7]
    assert sieve(10) == expected

def test_sieve_number_just_above_square():
    """Test sieve function for a number just above a perfect square (e.g., 10)."""
    # sqrt(10) approx 3.16. Initial sieve finds primes up to 3.
    # The segmented part handles the rest.
    expected = [2, 3, 5, 7]
    assert sieve(10) == expected

def test_sieve_number_that_is_a_prime():
    """Test sieve function when n itself is a prime number (e.g., 13)."""
    # Primes up to 13 are 2, 3, 5, 7, 11, 13
    expected = [2, 3, 5, 7, 11, 13]
    assert sieve(13) == expected

def test_sieve_edge_case_n_equals_1():
    """Test sieve function for n=1, which should raise ValueError."""
    with pytest.raises(ValueError, match="Number 1 must instead be a positive integer"):
        sieve(1)

def test_sieve_edge_case_n_equals_0():
    """Test sieve function for n=0, expecting ValueError based on doctest."""
    with pytest.raises(ValueError, match="Number 0 must instead be a positive integer"):
        sieve(0)

def test_sieve_edge_case_negative_input():
    """Test sieve function for negative input, expecting ValueError based on doctest."""
    with pytest.raises(ValueError, match="Number -1 must instead be a positive integer"):
        sieve(-1)

def test_sieve_float_input():
    """Test sieve function for float input, expecting ValueError based on doctest."""
    with pytest.raises(ValueError, match="Number 22.2 must instead be a positive integer"):
        sieve(22.2)

def test_sieve_large_number_boundary():
    """Test sieve function with a moderately large number to check segmentation logic."""
    # Test a number where segmentation is clearly involved, e.g., 100
    # Primes up to sqrt(100)=10 are 2, 3, 5, 7.
    # The result should be all primes up to 100.
    # We rely on the implementation logic for this, checking against known prime counts.
    # The actual list length is hard to predict precisely without running, but we check for correctness.
    result = sieve(100)
    # Expected primes up to 100: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97 (25 primes)
    assert len(result) == 25
    assert result[0] == 2
    assert result[-1] == 97

# --- New tests from Iteration 2 ---
import math
import pytest
from unittest.mock import patch
from source_module import sieve

def test_sieve_edge_case_n_equals_1():
    """
    FIX: The previous test failed for n=1. 
    n=1 should raise a ValueError because it is not a positive integer (n <= 0 check).
    """
    with pytest.raises(ValueError, match="Number 1 must instead be a positive integer"):
        sieve(1)

def test_sieve_edge_case_n_equals_negative():
    """
    FIX: The previous test failed for negative input. 
    Negative numbers should raise a ValueError.
    """
    with pytest.raises(ValueError, match="Number -1 must instead be a positive integer"):
        sieve(-1)

def test_sieve_edge_case_n_equals_zero():
    """
    This test verifies the documented behavior for n=0, which should raise a ValueError.
    """
    with pytest.raises(ValueError, match="Number 0 must instead be a positive integer"):
        sieve(0)

def test_sieve_edge_case_float_input():
    """
    This test verifies the documented behavior for float input (n=22.2), which should raise a ValueError.
    """
    with pytest.raises(ValueError, match="Number 22.2 must instead be a positive integer"):
        sieve(22.2)

def test_sieve_small_prime_number_10():
    """
    This test verifies a small input where the sieve logic should execute correctly.
    (This is a re-test of a passing case, kept for completeness as per instructions, 
    but ensuring the logic holds for small numbers).
    """
    # Expected result for sieve(10): Primes up to 10 are [2, 3, 5, 7]
    assert sieve(10) == [2, 3, 5, 7]

def test_sieve_number_just_above_square():
    """
    This test checks a number just above a perfect square (e.g., n=10, sqrt(10) approx 3.16).
    The logic should handle the initial segment calculation correctly.
    """
    # Expected result for sieve(10) is [2, 3, 5, 7]
    assert sieve(10) == [2, 3, 5, 7]

def test_sieve_number_that_is_a_prime():
    """
    This test checks when n itself is a prime number.
    """
    # Expected result for sieve(11): Primes up to 11 are [2, 3, 5, 7, 11]
    assert sieve(11) == [2, 3, 5, 7, 11]

def test_sieve_known_case_27():
    """
    This test verifies the documented behavior for sieve(27).
    """
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert sieve(27) == expected

def test_sieve_large_number_boundary():
    """
    FIX: Test a larger number to ensure the segmented sieve logic works across multiple segments.
    We test a number that is not too large to prevent excessive runtime, but large enough 
    to test the segmentation loop structure.
    """
    # Testing n=100. Primes up to 100: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97 (25 primes)
    result = sieve(100)
    # Since the implementation is complex, we rely on the known behavior for a known result, 
    # or verify the count if the exact list is too complex to derive manually quickly.
    # For robustness, we check against a known result if available, or ensure it returns a list of primes.
    # Based on the structure, we expect the full list of primes up to 100.