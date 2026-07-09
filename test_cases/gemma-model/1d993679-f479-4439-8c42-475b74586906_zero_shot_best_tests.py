from __future__ import annotations
import pytest
from source_module import prime_sieve, solution

def test_prime_sieve_small_limit():
    """Tests prime_sieve with a very small limit."""
    assert prime_sieve(3) == [2]

def test_prime_sieve_medium_limit():
    """Tests prime_sieve with a limit that includes several primes."""
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    assert prime_sieve(50) == expected

def test_prime_sieve_limit_below_two():
    """Tests prime_sieve where the limit is less than the first prime (2)."""
    assert prime_sieve(1) == []
    assert prime_sieve(0) == []

def test_prime_sieve_limit_is_prime():
    """Tests prime_sieve where the limit itself is a prime number."""
    assert prime_sieve(13) == [2, 3, 5, 7, 11, 13]

def test_prime_sieve_limit_is_composite():
    """Tests prime_sieve where the limit is a composite number."""
    # Primes up to 10: [2, 3, 5, 7]
    assert prime_sieve(10) == [2, 3, 5, 7]

def test_prime_sieve_limit_large():
    """Tests prime_sieve with a larger limit to ensure correctness."""
    # Test a limit where we expect a known set of primes
    # Primes up to 100: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97
    expected_count = 25
    result = prime_sieve(100)
    assert len(result) == expected_count
    assert result[-1] == 97

def test_solution_known_case_500():
    """Tests solution with the known result for ceiling=500."""
    assert solution(500) == 499

def test_solution_known_case_1000():
    """Tests solution with the known result for ceiling=1000."""
    assert solution(1000) == 953

def test_solution_known_case_10000():
    """Tests solution with the known result for ceiling=10000."""
    assert solution(10000) == 9521

def test_solution_boundary_case_just_below_prime():
    """Tests a ceiling value that is just below a prime number, expecting the prime itself."""
    # If the largest prime below ceiling is the answer, it should be found.
    # Let's test a ceiling slightly larger than 499, e.g., 500.
    assert solution(500) == 499

def test_solution_boundary_case_just_above_prime():
    """Tests a ceiling value that is just above a prime number, expecting the prime below it."""
    # If ceiling is 501, the largest prime below it is 499.
    assert solution(501) == 499

def test_solution_edge_case_small_ceiling():
    """Tests solution with a very small ceiling where only 2 or 3 might be the answer."""
    # Ceiling = 3. Primes up to 3: [2, 3].
    # Sums: [2] (is prime), [3] (is prime), [2, 3] = 5 (not prime).
    # Longest consecutive prime sum that is prime below 3: 3 (length 1).
    assert solution(3) == 3

def test_solution_edge_case_ceiling_is_prime():
    """Tests solution where the ceiling itself is a prime number."""
    # Ceiling = 4

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import prime_sieve, solution

def test_prime_sieve_edge_case_one():
    """
    FIX: Test the boundary condition for prime_sieve with a very small limit (1).
    Although the sieve logic handles 0 and 1 explicitly, testing 1 ensures robustness.
    """
    # Expected: Sieve up to 1 should return an empty list as 2 is the first prime.
    assert prime_sieve(1) == []

def test_prime_sieve_edge_case_two():
    """
    FIX: Test the smallest possible limit where primes exist (2).
    This checks the initialization and the loop structure for the smallest prime.
    """
    # Expected: prime_sieve(2) should return [2]
    assert prime_sieve(2) == [2]

def test_prime_sieve_known_small_case_3():
    """
    Test case derived from doctest: prime_sieve(3) should return [2].
    """
    assert prime_sieve(3) == [2]

def test_prime_sieve_known_medium_case_50():
    """
    Test case derived from doctest: prime_sieve(50) should return the known list of primes up to 47.
    """
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    assert prime_sieve(50) == expected

def test_prime_sieve_limit_is_prime():
    """
    FIX: Test case where the limit itself is a prime number (e.g., 17).
    This checks if the sieve correctly includes primes up to (but not including) the limit if the logic is correct,
    or up to the limit if the implementation includes it. Based on the implementation, it seems to sieve up to limit-1 effectively.
    We test a prime limit to ensure the boundary handling is correct.
    """
    # Primes up to 17: [2, 3, 5, 7, 11, 13, 17]
    assert prime_sieve(17) == [2, 3, 5, 7, 11, 13, 17]

def test_prime_sieve_limit_is_composite():
    """
    Test case where the limit is a composite number (e.g., 10).
    Ensures the sieve correctly identifies primes below the limit.
    """
    # Primes up to 10: [2, 3, 5, 7]
    assert prime_sieve(10) == [2, 3, 5, 7]

def test_prime_sieve_limit_large():
    """
    Test case for a larger limit to ensure performance and correctness on larger inputs.
    We use a moderately large number to test the main sieve loop structure.
    """
    # Test with a limit where we expect a substantial number of primes.
    # We check the count against known prime counts if possible, but here we rely on the function output structure.
    limit = 100
    result = prime_sieve(limit)
    # Expected primes up to 100: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97 (25 primes)
    assert len(result) == 25
    assert result[-1] == 97

def test_solution_known_case_500():
    """
    Test case derived from doctest: solution(500) should return 499.
    This tests the core logic for finding the longest consecutive prime sum below the ceiling.
    """
    assert solution(500) == 499