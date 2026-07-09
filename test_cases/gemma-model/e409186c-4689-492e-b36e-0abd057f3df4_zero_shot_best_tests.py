from math import sqrt
import pytest
from source_module import sum_of_divisors, solution

def test_sum_of_divisors_perfect_number():
    """Test sum_of_divisors for a perfect number (d(n) = n)."""
    # Proper divisors of 6 are 1, 2, 3. Sum = 6.
    assert sum_of_divisors(6) == 6

def test_sum_of_divisors_deficient_number():
    """Test sum_of_divisors for a deficient number (d(n) < n)."""
    # Proper divisors of 10 are 1, 2, 5. Sum = 8.
    assert sum_of_divisors(10) == 8

def test_sum_of_divisors_abundant_number():
    """Test sum_of_divisors for an abundant number (d(n) > n)."""
    # Proper divisors of 12 are 1, 2, 3, 4, 6. Sum = 16.
    assert sum_of_divisors(12) == 16

def test_sum_of_divisors_prime_number():
    """Test sum_of_divisors for a prime number (d(p) = 1)."""
    # Proper divisors of 7 are 1. Sum = 1.
    assert sum_of_divisors(7) == 1

def test_sum_of_divisors_one():
    """Test sum_of_divisors for n=1 (edge case)."""
    # Proper divisors of 1: None. The loop range(1, 2) runs for i=1.
    # i=1, sqrt(1)=1. i == sqrt(n) is true. total += 1. Returns 1 - 1 = 0.
    assert sum_of_divisors(1) == 0

def test_sum_of_divisors_square_number():
    """Test sum_of_divisors for a perfect square (e.g., 36)."""
    # Proper divisors of 36: 1, 2, 3, 4, 6, 9, 12, 18. Sum = 55.
    assert sum_of_divisors(36) == 55

def test_sum_of_divisors_large_number():
    """Test sum_of_divisors for a moderately large composite number."""
    # Proper divisors of 100: 1, 2, 4, 5, 10, 20, 25, 50. Sum = 117.
    assert sum_of_divisors(100) == 117

def test_sum_of_divisors_boundary_case_small():
    """Test sum_of_divisors for a small number (e.g., 2)."""
    # Proper divisors of 2: 1. Sum = 1.
    assert sum_of_divisors(2) == 1

def test_sum_of_divisors_boundary_case_perfect():
    """Test sum_of_divisors for a perfect number (e.g., 28)."""
    # Proper divisors of 28: 1, 2, 4, 7, 14. Sum = 28.
    assert sum_of_divisors(28) == 28

def test_solution_known_values_10000():
    """Test solution with the known result for n=10000."""
    assert solution(10000) == 31626

def test_solution_known_values_5000():
    """Test solution with the known result for n=5000."""
    assert solution(5000) == 8442

def test_solution_known_values_1000():
    """Test solution with the known result for n=1000."""
    assert solution(1000) == 504

def test_solution_known_values_100():
    """Test solution with the known result for n=100."""
    assert solution(100) == 0

def test_solution_known_values_50():
    """Test solution with the known result for n=50."""