import pytest
import math
from source_module import prime_factors, number_of_divisors, sum_of_divisors, euler_phi

def test_prime_factors_standard_case():
    """Test prime_factors with a composite number (100)."""
    expected = [2, 2, 5, 5]
    assert prime_factors(100) == expected

def test_prime_factors_prime_number():
    """Test prime_factors with a prime number (13)."""
    expected = [13]
    assert prime_factors(13) == expected

def test_prime_factors_power_of_two():
    """Test prime_factors with a power of two (32)."""
    expected = [2, 2, 2, 2, 2]
    assert prime_factors(32) == expected

def test_prime_factors_large_number():
    """Test prime_factors with a larger composite number (91 = 7*13)."""
    expected = [7, 13]
    assert prime_factors(91) == expected

def test_prime_factors_edge_case_zero():
    """Test prime_factors with 0, expecting ValueError."""
    with pytest.raises(ValueError, match="Only positive integers have prime factors"):
        prime_factors(0)

def test_prime_factors_edge_case_negative():
    """Test prime_factors with a negative number, expecting ValueError."""
    with pytest.raises(ValueError, match="Only positive integers have prime factors"):
        prime_factors(-10)

def test_number_of_divisors_standard_case():
    """Test number_of_divisors for 100, expecting 9."""
    assert number_of_divisors(100) == 9

def test_number_of_divisors_prime_power():
    """Test number_of_divisors for a prime power (8 = 2^3, divisors: 1, 2, 4, 8 -> 4 divisors)."""
    assert number_of_divisors(8) == 4

def test_number_of_divisors_prime_number():
    """Test number_of_divisors for a prime number (7, divisors: 1, 7 -> 2 divisors)."""
    assert number_of_divisors(7) == 2

def test_number_of_divisors_edge_case_one():
    """Test number_of_divisors for 1 (divisor: 1 -> 1 divisor)."""
    assert number_of_divisors(1) == 1

def test_number_of_divisors_edge_case_zero():
    """Test number_of_divisors with 0, expecting ValueError."""
    with pytest.raises(ValueError, match="Only positive numbers are accepted"):
        number_of_divisors(0)

def test_number_of_divisors_edge_case_negative():
    """Test number_of_divisors with a negative number, expecting ValueError."""
    with pytest.raises(ValueError, match="Only positive numbers are accepted"):
        number_of_divisors(-10)

def test_sum_of_divisors_standard_case():
    """Test sum_of_divisors for 100, expecting 217."""
    assert sum_of_divisors(100) == 217

def test_sum_of_divisors_prime_power():
    """Test sum_of_divisors for a prime power (8, divisors: 1, 2, 4, 8 -> 15)."""
    # Divisors of 8 are 1, 2, 4, 8. Sum = 15.
    assert sum_of_divisors(8) == 15

def test_sum_of_divisors_prime_number():
    """Test sum_of_divisors for a prime number (7, divisors: 1, 7 -> 8)."""
    assert sum_of_divisors(7) == 8

def test_sum_of_divisors_edge_case_one():
    """Test sum_of_divisors for 1 (divisor: 1 -> 1)."""
    assert sum_of_divisors(1) == 1

# --- New tests from Iteration 2 ---
import math
import pytest
from unittest.mock import patch
from source_module import prime_factors, number_of_divisors, sum_of_divisors, euler_phi

def test_prime_factors_edge_case_one():
    """
    FIX: Test the case where n=1, which should return an empty list as 1 has no prime factors.
    This covers a boundary condition not explicitly tested by the provided doctests.
    """
    assert prime_factors(1) == []

def test_prime_factors_large_prime():
    """
    Test case for a large prime number to ensure the final 'if n > 2' condition works correctly.
    """
    # 97 is a prime number
    assert prime_factors(97) == [97]

def test_number_of_divisors_power_of_two():
    """
    Test case for a power of two (e.g., 8 = 2^3). This tests the logic for counting divisors.
    """
    # Divisors of 8 are 1, 2, 4, 8 (4 divisors)
    assert number_of_divisors(8) == 4

def test_number_of_divisors_composite():
    """
    Test a composite number (e.g., 12 = 2^2 * 3^1). Divisors: (2+1)*(1+1) = 6.
    """
    assert number_of_divisors(12) == 6

def test_sum_of_divisors_prime_number():
    """
    Test the sum of divisors for a prime number (e.g., 7). Divisors are 1 and 7, sum is 8.
    """
    assert sum_of_divisors(7) == 8

def test_sum_of_divisors_perfect_square():
    """
    Test the sum of divisors for a perfect square (e.g., 36). Divisors: 1, 2, 3, 4, 6, 9, 12, 18, 36. Sum = 91.
    """
    assert sum_of_divisors(36) == 91

def test_euler_phi_prime_number():
    """
    Test Euler's phi function for a prime number (p-1). phi(7) = 6.
    """
    assert euler_phi(7) == 6

def test_euler_phi_power_of_prime():
    """
    Test Euler's phi function for a prime power (p^k). phi(8) = 8 * (1 - 1/2) = 4.
    """
    assert euler_phi(8) == 4

def test_euler_phi_composite():
    """
    Test Euler's phi function for a composite number (e.g., 10). phi(10) = 10 * (1 - 1/2) * (1 - 1/5) = 10 * 1/2 * 4/5 = 4.
    """
    assert euler_phi(10) == 4

def test_euler_phi_large_number():
    """
    Test Euler's phi function for a larger composite number (e.g., 12). phi(12) = 12 * (1 - 1/2) * (1 - 1/3) = 12 * 1/2 * 2/3 = 4.
    """
    assert euler_phi(12) == 4