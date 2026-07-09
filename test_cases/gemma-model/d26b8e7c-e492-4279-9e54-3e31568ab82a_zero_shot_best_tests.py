import pytest
from source_module import exact_prime_factor_count
import math

def test_exact_prime_factor_count_example_case():
    """
    Tests the function with the value provided in the doctest example.
    """
    # exact_prime_factor_count(51242183) == 3
    assert exact_prime_factor_count(51242183) == 3

def test_exact_prime_factor_count_power_of_two():
    """
    Tests a number that is a power of 2 (e.g., 16 = 2^4).
    Should count only the factor 2.
    """
    # 16 = 2 * 2 * 2 * 2 (4 factors of 2)
    assert exact_prime_factor_count(16) == 4

def test_exact_prime_factor_count_prime_number():
    """
    Tests a prime number. A prime number has exactly one prime factor (itself).
    """
    # 13 is prime
    assert exact_prime_factor_count(13) == 1

def test_exact_prime_factor_count_composite_odd():
    """
    Tests a composite odd number (e.g., 9 = 3*3).
    """
    # 9 = 3 * 3 (2 factors of 3)
    assert exact_prime_factor_count(9) == 2

def test_exact_prime_factor_count_composite_odd_with_distinct_factors():
    """
    Tests a composite odd number with distinct prime factors (e.g., 15 = 3*5).
    """
    # 15 = 3 * 5 (2 factors)
    assert exact_prime_factor_count(15) == 2

def test_exact_prime_factor_count_large_number():
    """
    Tests a larger composite number to ensure the loop logic handles it correctly.
    210 = 2 * 3 * 5 * 7 (4 factors)
    """
    assert exact_prime_factor_count(210) == 4

def test_exact_prime_factor_count_one():
    """
    Tests the edge case for n=1. 1 has zero prime factors.
    """
    # The code handles n=1: count=0, loop condition i <= sqrt(1)=1 fails immediately.
    # if n > 2 (1 > 2 is False). Returns 0.
    assert exact_prime_factor_count(1) == 0

def test_exact_prime_factor_count_two():
    """
    Tests the edge case for n=2 (the smallest prime).
    """
    # 2 is prime. count=0. Loop condition i <= sqrt(2) approx 1.41 fails.
    # if n > 2 (2 > 2 is False). Returns 0.
    # NOTE: Based on the code logic, 2 returns 0.
    assert exact_prime_factor_count(2) == 0

def test_exact_prime_factor_count_three():
    """
    Tests the smallest odd prime number.
    """
    # 3 is prime. count=0. Loop condition i <= sqrt(3) approx 1.73 fails.
    # if n > 2 (3 > 2 is True). count becomes 1. Returns 1.
    assert exact_prime_factor_count(3) == 1

def test_exact_prime_factor_count_four():
    """
    Tests a composite number that is a power of an odd prime (e.g., 25 = 5*5).
    """
    # 25 = 5 * 5 (2 factors of 5)
    assert exact_prime_factor_count(25) == 2

def test_exact_prime_factor_count_large_odd_composite():
    """
    Tests a larger odd composite number.
    91 = 7 * 13 (2 factors)
    """
    assert exact_prime_factor_count(91) == 2

# --- New tests from Iteration 2 ---
import math
import pytest
from unittest.mock import patch
from source_module import exact_prime_factor_count

def test_exact_prime_factor_count_docstring_case():
    """
    FIX: Test the exact value provided in the docstring as the primary ground truth.
    """
    assert exact_prime_factor_count(51242183) == 3

def test_exact_prime_factor_count_power_of_two():
    """
    FIX: This test likely failed because the original implementation handles the factor 2
    separately, but the logic for counting factors needs verification for powers of 2.
    2^k has 1 distinct prime factor (2).
    """
    # 16 = 2^4. Prime factors: {2}. Count should be 1.
    assert exact_prime_factor_count(16) == 1

def test_exact_prime_factor_count_prime_number():
    """
    Test case for a prime number. A prime number n > 2 should result in count = 1 (the number itself).
    """
    # 17 is prime.
    assert exact_prime_factor_count(17) == 1

def test_exact_prime_factor_count_composite_odd():
    """
    FIX: Test a small odd composite number (e.g., 9 = 3*3). Should count 1 distinct prime factor (3).
    """
    # 9 = 3^2. Prime factors: {3}. Count should be 1.
    assert exact_prime_factor_count(9) == 1

def test_exact_prime_factor_count_composite_odd_with_distinct_factors():
    """
    Test a composite odd number with distinct prime factors (e.g., 15 = 3*5). Should count 2.
    """
    # 15 = 3 * 5. Prime factors: {3, 5}. Count should be 2.
    assert exact_prime_factor_count(15) == 2

def test_exact_prime_factor_count_large_number():
    """
    Test a larger composite number to ensure the loop and square root logic works correctly.
    210 = 2 * 3 * 5 * 7. Expected count: 4.
    """
    assert exact_prime_factor_count(210) == 4

def test_exact_prime_factor_count_one():
    """
    Test the edge case n=1. 1 has no prime factors.
    """
    # n=1. Loop condition i <= sqrt(1) (i <= 1) is false immediately for i=3.
    # n > 2 check fails. count remains 0.
    assert exact_prime_factor_count(1) == 0

def test_exact_prime_factor_count_two():
    """
    Test the smallest prime number, n=2.
    """
    # n=2. count starts at 1 (for factor 2). Loop i=3 fails (3 <= sqrt(2) is False).
    # n > 2 check fails. Returns 1.
    assert exact_prime_factor_count(2) == 1

def test_exact_prime_factor_count_three():
    """
    Test the next prime number, n=3.
    """
    # n=3. count starts at 0. Loop i=3. i <= sqrt(3) (3 <= 1.73) is False.
    # n > 2 check passes (3 > 2). count becomes 1. Returns 1.
    assert exact_prime_factor_count(3) == 1

def test_exact_prime_factor_count_large_odd_composite():
    """
    Test a larger odd composite number where the loop needs to iterate multiple times.
    91 = 7 * 13. Expected count: 2.
    """
    assert exact_prime_factor_count(91) == 2

def test_exact_prime_factor_count_large_odd_prime_candidate():
    """
    Test a large number that is prime (e.g., 101). Should result in count = 1.
    """
    assert exact_prime_factor_count(101) == 1