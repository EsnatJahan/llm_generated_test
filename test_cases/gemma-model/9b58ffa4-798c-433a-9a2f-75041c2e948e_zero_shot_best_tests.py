import math
import pytest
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
    """Test prime_factors with a larger composite number (99)."""
    # 99 = 3 * 3 * 11
    expected = [3, 3, 11]
    assert prime_factors(99) == expected

def test_prime_factors_one():
    """Test prime_factors with 1 (should return empty list as per logic, though logic handles n>0)."""
    # Based on logic: n=1. Loop for 2 skips. Range(3, int(sqrt(1))+1, 2) is range(3, 2, 2) -> empty. n > 2 is false. Returns [].
    expected = []
    assert prime_factors(1) == expected

def test_prime_factors_zero_raises_value_error():
    """Test prime_factors raises ValueError for n=0."""
    with pytest.raises(ValueError, match="Only positive integers have prime factors"):
        prime_factors(0)

def test_prime_factors_negative_raises_value_error():
    """Test prime_factors raises ValueError for negative input."""
    with pytest.raises(ValueError, match="Only positive integers have prime factors"):
        prime_factors(-10)

def test_number_of_divisors_standard_case():
    """Test number_of_divisors for 100, expecting 9 divisors."""
    expected = 9
    assert number_of_divisors(100) == expected

def test_number_of_divisors_prime_power():
    """Test number_of_divisors for a prime power (8 = 2^3). Divisors: 1, 2, 4, 8 (4 divisors)."""
    expected = 4
    assert number_of_divisors(8) == expected

def test_number_of_divisors_prime_number():
    """Test number_of_divisors for a prime number (7). Divisors: 1, 7 (2 divisors)."""
    expected = 2
    assert number_of_divisors(7) == expected

def test_number_of_divisors_one():
    """Test number_of_divisors for 1. Divisors: 1 (1 divisor)."""
    expected = 1
    assert number_of_divisors(1) == expected

def test_number_of_divisors_zero_raises_value_error():
    """Test number_of_divisors raises ValueError for n=0."""
    with pytest.raises(ValueError, match="Only positive numbers are accepted"):
        number_of_divisors(0)

def test_number_of_divisors_negative_raises_value_error():
    """Test number_of_divisors raises ValueError for negative input."""
    with pytest.raises(ValueError, match="Only positive numbers are accepted"):
        number_of_divisors(-10)

def test_sum_of_divisors_standard_case():
    """Test sum_of_divisors for 100, expecting 217."""
    expected = 217
    assert sum_of_divisors(100) == expected

def test_sum_of_divisors_prime_power():
    """Test sum_of_divisors for a prime power (8 = 2^3). Divisors sum: 1+2+4+8 = 15."""
    expected = 15
    assert sum_of_divisors(8) == expected

# --- New tests from Iteration 2 ---
import math
import pytest
from unittest.mock import patch
from source_module import prime_factors, number_of_divisors, sum_of_divisors, euler_phi

def test_prime_factors_edge_case_one():
    """Test prime_factors with input n=1, which is a boundary case."""
    # FIX: Ensure the logic handles n=1 correctly. 1 has no prime factors.
    # Based on the code: n=1 skips the while loop for 2, the range(3, int(sqrt(1))+1, 2) is range(3, 2, 2) which is empty.
    # The final check `if n > 2:` (where n is 1) is false. It should return [].
    assert prime_factors(1) == []

def test_number_of_divisors_power_of_two():
    """Test number_of_divisors with a power of two (e.g., 8)."""
    # FIX: Test a power of two to ensure the logic for counting divisors is correct.
    # 8 = 2^3. Divisors are 1, 2, 4, 8 (4 divisors).
    assert number_of_divisors(8) == 4

def test_sum_of_divisors_prime_number():
    """Test sum_of_divisors for a prime number (e.g., 7)."""
    # FIX: Test a prime number to ensure the logic for sum of divisors is correct.
    # Divisors of 7 are 1, 7. Sum = 8.
    assert sum_of_divisors(7) == 8

def test_euler_phi_prime_number():
    """Test euler_phi for a prime number (e.g., 7)."""
    # FIX: Test euler_phi for a prime number. phi(p) = p - 1. phi(7) = 6.
    assert euler_phi(7) == 6

def test_prime_factors_large_composite():
    """Test prime_factors with a larger composite number to ensure sqrt logic works."""
    # FIX: Test a larger composite number to stress the loop boundary and factorization.
    # 12 = 2*2*3. Expected: [2, 2, 3]
    assert prime_factors(12) == [2, 2, 3]

def test_number_of_divisors_composite():
    """Test number_of_divisors for a composite number (e.g., 12)."""
    # FIX: Test a composite number to ensure the divisor counting logic is robust.
    # 12 = 2^2 * 3^1. Number of divisors = (2+1)*(1+1) = 6.
    assert number_of_divisors(12) == 6

def test_sum_of_divisors_composite():
    """Test sum_of_divisors for a composite number (e.g., 12)."""
    # FIX: Test a composite number to ensure the sum of divisors logic is robust.
    # Divisors of 12 are 1, 2, 3, 4, 6, 12. Sum = 28.
    assert sum_of_divisors(12) == 28

def test_euler_phi_composite():
    """Test euler_phi for a composite number (e.g., 12)."""
    # FIX: Test euler_phi for a composite number. phi(12) = 12 * (1 - 1/2) * (1 - 1/3) = 12 * 1/2 * 2/3 = 4.
    assert euler_phi(12) == 4

def test_prime_factors_zero_raises_value_error():
    """Test prime_factors raises ValueError for n=0, as per docstring."""
    # This test verifies the explicit check for n <= 0.
    with pytest.raises(ValueError, match="Only positive integers have prime factors"):
        prime_factors(0)

def test_prime_factors_negative_raises_value_error():
    """Test prime_factors raises ValueError for negative input, as per docstring."""
    # This test verifies the explicit check for n <= 0.
    with pytest.raises(ValueError, match="Only positive integers have prime factors"):
        prime_factors(-10)