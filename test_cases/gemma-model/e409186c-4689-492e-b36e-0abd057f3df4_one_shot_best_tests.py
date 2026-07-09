import pytest
from source_module import sum_of_divisors, solution
from math import sqrt

def test_sum_of_divisors_perfect_number():
    """Test sum_of_divisors for a perfect number (where d(n) = n)."""
    # Proper divisors of 6 are 1, 2, 3. Sum = 6.
    assert sum_of_divisors(6) == 6

def test_sum_of_divisors_prime_number():
    """Test sum_of_divisors for a prime number (where d(n) = 1)."""
    # Proper divisors of 7 are 1. Sum = 1.
    assert sum_of_divisors(7) == 1

def test_sum_of_divisors_composite_number():
    """Test sum_of_divisors for a composite number (e.g., 12)."""
    # Proper divisors of 12 are 1, 2, 3, 4, 6. Sum = 16.
    assert sum_of_divisors(12) == 16

def test_sum_of_divisors_edge_case_one():
    """Test sum_of_divisors for n=1."""
    # Proper divisors of 1: None. The loop range(1, 2) runs for i=1.
    # i=1: 1 % 1 == 0. i == sqrt(1). total += 1. Returns 1 - 1 = 0.
    assert sum_of_divisors(1) == 0

def test_sum_of_divisors_edge_case_square():
    """Test sum_of_divisors for a perfect square (e.g., 9)."""
    # Proper divisors of 9 are 1, 3. Sum = 4.
    assert sum_of_divisors(9) == 4

def test_sum_of_divisors_large_number():
    """Test sum_of_divisors for a larger number (e.g., 220)."""
    # Proper divisors of 220: 1, 2, 4, 5, 10, 11, 20, 22, 44, 55, 110. Sum = 284.
    assert sum_of_divisors(220) == 284

def test_solution_known_value_10000():
    """Test solution with the known correct value for n=10000."""
    assert solution(10000) == 31626

def test_solution_known_value_5000():
    """Test solution with the known correct value for n=5000."""
    assert solution(5000) == 8442

def test_solution_known_value_1000():
    """Test solution with the known correct value for n=1000."""
    assert solution(1000) == 504

def test_solution_known_value_100():
    """Test solution with the known correct value for n=100."""
    assert solution(100) == 0

def test_solution_known_value_50():
    """Test solution with the known correct value for n=50."""
    assert solution(50) == 0

def test_solution_edge_case_small_n():
    """Test solution for very small n where no amicable pairs exist."""
    assert solution(10) == 0