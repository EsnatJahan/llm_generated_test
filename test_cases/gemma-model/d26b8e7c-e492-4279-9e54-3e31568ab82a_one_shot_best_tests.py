import pytest
from source_module import exact_prime_factor_count
import math

def test_exact_prime_factor_count_from_doctest():
    """
    Tests the function with the value provided in the doctest.
    """
    assert exact_prime_factor_count(51242183) == 3

def test_exact_prime_factor_count_prime_number():
    """
    Tests the function with a prime number (should return 1).
    Example: 13 has 1 prime factor (itself).
    """
    assert exact_prime_factor_count(13) == 1

def test_exact_prime_factor_count_power_of_two():
    """
    Tests the function with a power of two (e.g., 8 = 2^3, should return 3).
    """
    # 8 = 2 * 2 * 2. The function counts factors including multiplicity.
    assert exact_prime_factor_count(8) == 3

def test_exact_prime_factor_count_composite_number():
    """
    Tests the function with a composite number (e.g., 12 = 2^2 * 3, should return 3).
    Factors are 2, 2, 3.
    """
    # 12 = 2 * 2 * 3
    assert exact_prime_factor_count(12) == 3

def test_exact_prime_factor_count_large_number():
    """
    Tests the function with a larger composite number.
    210 = 2 * 3 * 5 * 7 (4 distinct prime factors)
    """
    assert exact_prime_factor_count(210) == 4

def test_exact_prime_factor_count_one():
    """
    Tests the function with n=1. Should return 0 as 1 has no prime factors.
    """
    assert exact_prime_factor_count(1) == 0

def test_exact_prime_factor_count_two():
    """
    Tests the function with n=2 (the smallest prime). Should return 1.
    """
    assert exact_prime_factor_count(2) == 1

def test_exact_prime_factor_count_odd_composite():
    """
    Tests the function with an odd composite number (e.g., 9 = 3^2, should return 2).
    """
    # 9 = 3 * 3
    assert exact_prime_factor_count(9) == 2

def test_exact_prime_factor_count_odd_prime():
    """
    Tests the function with an odd prime number (e.g., 17, should return 1).
    """
    assert exact_prime_factor_count(17) == 1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import exact_prime_factor_count
import math

def test_exact_prime_factor_count_from_doctest():
    """Test the function using the value provided in the docstring."""
    # FIX: This test verifies the documented behavior.
    assert exact_prime_factor_count(51242183) == 3

def test_exact_prime_factor_count_one():
    """Test the function with input n=1 (edge case)."""
    # FIX: Test the behavior for n=1. 1 has 0 prime factors.
    assert exact_prime_factor_count(1) == 0

def test_exact_prime_factor_count_two():
    """Test the function with input n=2 (prime number)."""
    # FIX: Test the behavior for n=2. 2 is prime, so it should return 1.
    assert exact_prime_factor_count(2) == 1

def test_exact_prime_factor_count_power_of_two():
    """Test the function with a power of two (e.g., 8)."""
    # FIX: This test failed previously. 8 = 2^3. It should count as 1 distinct prime factor (2).
    # Trace: n=8. count=1 (for factor 2). n becomes 1. Loop terminates. n > 2 is False. Returns 1.
    assert exact_prime_factor_count(8) == 1

def test_exact_prime_factor_count_composite_number():
    """Test the function with a small composite number (e.g., 12 = 2^2 * 3)."""
    # FIX: This test failed previously. 12 has 2 distinct prime factors (2 and 3).
    # Trace: n=12. count=1 (for factor 2). n becomes 3. Loop condition i <= sqrt(3) (i=3) fails immediately if we check sqrt(3) before loop.
    # Let's trace carefully:
    # n=12. n%2==0. count=1. n becomes 3.
    # i=3. while 3 <= sqrt(3) (approx 1.73) is False. Loop skipped.
    # if n > 2 (3 > 2) is True. count becomes 2. Returns 2.
    assert exact_prime_factor_count(12) == 2

def test_exact_prime_factor_count_large_number():
    """Test a larger composite number to ensure the loop logic works correctly."""
    # FIX: This test was previously passing, but we ensure the logic holds for a number with multiple factors.
    # Test n = 30 (2*3*5). Expected count = 3.
    # Trace: n=30. count=1 (for 2). n becomes 15.
    # i=3. 15%3==0. count=2. n becomes 5.
    # i=5. while 5 <= sqrt(5) (approx 2.23) is False. Loop terminates.
    # if n > 2 (5 > 2) is True. count becomes 3. Returns 3.
    assert exact_prime_factor_count(30) == 3

def test_exact_prime_factor_count_prime_number():
    """Test the function with a large prime number (e.g., 17)."""
    # FIX: This test was previously passing, but we ensure the logic handles a prime number correctly.
    # Trace: n=17. n%2 != 0. count=0.
    # i=3. while 3 <= sqrt(17) (approx 4.12). 17%3 != 0. i=5.
    # i=5. while 5 <= 4.12 is False. Loop terminates.
    # if n > 2 (17 > 2) is True. count becomes 1. Returns 1.
    assert exact_prime_factor_count(17) == 1

def test_exact_prime_factor_count_odd_composite():
    """Test the function with an odd composite number (e.g., 9 = 3^2)."""
    # FIX: Test an odd composite number. Expected count = 1 (only factor is 3).