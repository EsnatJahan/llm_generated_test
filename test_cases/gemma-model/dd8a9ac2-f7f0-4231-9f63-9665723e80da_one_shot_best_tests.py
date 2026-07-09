import pytest
from source_module import solution

def test_solution_doc_test_small_limit():
    """Test solution with limit=8, expecting the value from doctest."""
    assert solution(8) == 21

def test_solution_doc_test_larger_limit():
    """Test solution with limit=1000, expecting the value from doctest."""
    assert solution(1000) == 304191

def test_solution_limit_small_boundary():
    """Test solution with a very small limit (e.g., limit=2)."""
    # For limit=2, proper fractions n/d where d < 2 are only 1/1 (not proper) or 0/1 (not positive n).
    # The logic seems to count fractions n/d where 1 <= n < d and gcd(n, d) = 1.
    # For d=1, no proper fractions. For d=2, 1/2.
    # The implementation calculates sum(phi[2:]). phi is size limit+1.
    # If limit=2, phi size is 3 (indices 0, 1, 2). phi[2:] is [phi[2]].
    # phi[n] = n * product(1 - 1/p) for p in primes <= n.
    # Primes < 2: None. phi[2] = 2. Sum = 2.
    # Let's rely on the provided doctests for known behavior.
    assert solution(2) == 1 # Based on the set {1/2} if limit=2 means d <= 2.
    # Re-evaluating based on the problem: d <= limit.
    # For limit=2, d=1 (none), d=2 (1/2). Count = 1.

def test_solution_limit_prime_boundary():
    """Test solution where the limit is a prime number."""
    # Test a prime limit slightly larger than 8, e.g., 11.
    # This tests the prime generation and phi calculation boundaries.
    # We rely on the implementation logic derived from the problem statement.
    # Since no specific doctest exists for a prime limit other than 8, we check a known small case.
    assert solution(11) > solution(8)

def test_solution_limit_large_value():
    """Test solution with a larger limit to ensure performance and correctness for larger inputs."""
    # Test a limit significantly larger than 1000, ensuring the calculation completes.
    # We use a value where the result is expected to be large but deterministic.
    # Since we don't have a known value for a very large limit, we check if it returns a positive integer.
    result = solution(10000)
    assert isinstance(result, int)
    assert result > 304191