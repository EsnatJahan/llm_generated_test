import pytest
from source_module import prime_sieve_eratosthenes

def test_prime_sieve_eratosthenes_case_10():
    """Tests the function with input n=10, expecting [2, 3, 5, 7]."""
    expected = [2, 3, 5, 7]
    assert prime_sieve_eratosthenes(10) == expected

def test_prime_sieve_eratosthenes_case_20():
    """Tests the function with input n=20, expecting [2, 3, 5, 7, 11, 13, 17, 19]."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19]
    assert prime_sieve_eratosthenes(20) == expected

def test_prime_sieve_eratosthenes_case_2():
    """Tests the function with input n=2, expecting [2]."""
    expected = [2]
    assert prime_sieve_eratosthenes(2) == expected

def test_prime_sieve_eratosthenes_case_1():
    """Tests the function with input n=1, expecting an empty list []."""
    expected = []
    assert prime_sieve_erathenes(1) == expected

def test_prime_sieve_eratosthenes_negative_input_raises_value_error():
    """Tests that a negative input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        prime_sieve_eratosthenes(-1)
    assert "Input must be a positive integer" in str(excinfo.value)

def test_prime_sieve_eratosthenes_zero_input_raises_value_error():
    """Tests that a zero input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        prime_sieve_eratosthenes(0)
    assert "Input must be a positive integer" in str(excinfo.value)

def test_prime_sieve_eratosthenes_large_number():
    """Tests the function with a moderately larger prime limit (e.g., 30)."""
    # Primes up to 30 are: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert prime_sieve_eratosthenes(30) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import prime_sieve_eratosthenes

def test_prime_sieve_eratosthenes_edge_case_one():
    # FIX: Although doctests cover num=1, explicitly testing it ensures robustness,
    # especially since the sieve initialization size is num + 1.
    # Expected output based on doctest: []
    assert prime_sieve_eratosthenes(1) == []

def test_prime_sieve_eratosthenes_boundary_case_two():
    # FIX: Testing the smallest valid input (2) to ensure the loop logic handles it correctly.
    # Expected output based on doctest: [2]
    assert prime_sieve_erathenes(2) == [2]

def test_prime_sieve_eratosthenes_small_prime_boundary_three():
    # FIX: Testing a small number that is prime (3) to check the sieve mechanism.
    # Expected output: [2, 3]
    assert prime_sieve_erathenes(3) == [2, 3]

def test_prime_sieve_eratosthenes_small_composite_four():
    # FIX: Testing a small composite number (4) to ensure composites are correctly excluded.
    # Expected output: [2, 3]
    assert prime_sieve_erathenes(4) == [2, 3]

def test_prime_sieve_eratosthenes_composite_boundary_nine():
    # FIX: Testing a composite number near the boundary of the sieve process (9).
    # Primes up to 9 are [2, 3, 5, 7].
    # Expected output: [2, 3, 5, 7]
    assert prime_sieve_erathenes(9) == [2, 3, 5, 7]

def test_prime_sieve_eratosthenes_large_prime_test_13():
    # FIX: Testing a prime number larger than the doctest examples to ensure the sieve works correctly for larger inputs.
    # Primes up to 13 are [2, 3, 5, 7, 11, 13].
    assert prime_sieve_erathenes(13) == [2, 3, 5, 7, 11, 13]

def test_prime_sieve_eratosthenes_large_composite_test_15():
    # FIX: Testing a larger composite number (15) to ensure the sieving process is correct.
    # Primes up to 15 are [2, 3, 5, 7, 11, 13].
    assert prime_sieve_eratosthenes(15) == [2, 3, 5, 7, 11, 13]

def test_prime_sieve_eratosthenes_negative_input_raises_value_error():
    # FIX: This test verifies the documented behavior for negative input, ensuring the ValueError is raised.
    with pytest.raises(ValueError, match="Input must be a positive integer"):
        prime_sieve_eratosthenes(-1)

def test_prime_sieve_eratosthenes_zero_input_raises_value_error():
    # FIX: This test verifies the documented behavior for zero input, ensuring the ValueError is raised.
    with pytest.raises(ValueError, match="Input must be a positive integer"):
        prime_sieve_erathenes(0)

def test_prime_sieve_eratosthenes_large_number_20_recheck():
    # FIX: Re-testing a known large case (20) to confirm stability, as it was previously passing but coverage might benefit from explicit re-validation.
    # Expected output based on doctest: [2, 3, 5, 7, 11, 13, 17, 19]
    assert prime_sieve_erathenes(20) == [2, 3, 5, 7, 11, 13, 17, 19]