import pytest
from source_module import triangle_number_generator, count_divisors, solution

def test_triangle_number_generator_first_terms():
    """Tests if triangle_number_generator yields the correct first few triangle numbers."""
    gen = triangle_number_generator()
    assert next(gen) == 1
    assert next(gen) == 3
    assert next(gen) == 6
    assert next(gen) == 10
    assert next(gen) == 15

def test_triangle_number_generator_large_number():
    """Tests if triangle_number_generator generates numbers correctly for a larger index."""
    # The 10th triangle number is 55
    assert next(triangle_number_generator(), 10) == 55

def test_count_divisors_prime_number():
    """Tests count_divisors for a prime number (should return 2)."""
    assert count_divisors(7) == 2

def test_count_divisors_power_of_prime():
    """Tests count_divisors for a power of a prime (e.g., 8 = 2^3, divisors = 4)."""
    # 8 = 2^3. Divisors: 1, 2, 4, 8 (count = 4)
    assert count_divisors(8) == 4

def test_count_divisors_composite_number():
    """Tests count_divisors for a composite number (e.g., 12 = 2^2 * 3^1, divisors = (2+1)*(1+1) = 6)."""
    # 12. Divisors: 1, 2, 3, 4, 6, 12 (count = 6)
    assert count_divisors(12) == 6

def test_count_divisors_perfect_square():
    """Tests count_divisors for a perfect square (e.g., 36 = 2^2 * 3^2, divisors = (2+1)*(2+1) = 9)."""
    # 36. Divisors: 1, 2, 3, 4, 6, 9, 12, 18, 36 (count = 9)
    assert count_divisors(36) == 9

def test_count_divisors_one():
    """Tests count_divisors for 1 (should return 1)."""
    assert count_divisors(1) == 1

def test_count_divisors_large_number():
    """Tests count_divisors for a moderately large number."""
    # 100 = 2^2 * 5^2. Divisors: (2+1)*(2+1) = 9
    assert count_divisors(100) == 9

def test_solution_known_correct_value():
    """Tests the solution function against the known correct value from documentation."""
    expected_value = 76576500
    assert solution() == expected_value

def test_solution_returns_correct_type():
    """Tests that the solution function returns an integer."""
    assert isinstance(solution(), int)

def test_solution_finds_first_number_over_500_divisors():
    """
    Tests that the solution correctly finds the first triangle number
    with more than 500 divisors, relying on the known correct result.
    """
    # This test relies on the internal logic being correct, verified by the known value.
    assert solution() > 0
    assert solution() == 76576500

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import triangle_number_generator, count_divisors, solution

def test_solution_returns_correct_value():
    """
    FIX: Test the solution function against the known correct value provided in the docstring.
    This ensures the core logic finds the correct triangle number with > 500 divisors.
    """
    assert solution() == 76576500

def test_triangle_number_generator_yields_correct_sequence_start():
    """
    FIX: Test the generator to ensure it starts correctly (1st term is 1).
    This covers the initial state of the generator.
    """
    gen = triangle_number_generator()
    assert next(gen) == 1

def test_triangle_number_generator_yields_correct_second_term():
    """
    FIX: Test the generator to ensure the second term is correct (3).
    This verifies the formula n*(n+1)//2 for n=2.
    """
    gen = triangle_number_generator()
    next(gen)
    assert next(gen) == 3

def test_count_divisors_for_prime_number():
    """
    FIX: Test count_divisors specifically for a prime number (e.g., 7).
    This covers the base case where the loop condition i*i <= n handles the factorization correctly,
    and the final 'if n > 1' handles the remaining prime factor.
    """
    # 7 is prime, divisors are 1, 7 (count = 2)
    assert count_divisors(7) == 2

def test_count_divisors_for_power_of_prime():
    """
    FIX: Test count_divisors for a power of a prime (e.g., 8 = 2^3).
    This tests the 'multiplicity' tracking within the inner loop.
    Divisors of 8 are 1, 2, 4, 8 (count = 4).
    """
    # 8 = 2^3. Multiplicity=3. divisors_count = 3 + 1 = 4.
    assert count_divisors(8) == 4

def test_count_divisors_for_composite_number():
    """
    FIX: Test count_divisors for a composite number (e.g., 12 = 2^2 * 3^1).
    This tests the interaction between the inner loop (for multiplicity) and the outer loop (for distinct prime factors).
    Divisors of 12 are 1, 2, 3, 4, 6, 12 (count = 6).
    """
    # 12 = 2*6. i=2: n becomes 3, multiplicity=2. divisors_count = 2+1 = 3.
    # i=3: i*i=9 > 3. Loop terminates.
    # n=3 > 1: divisors_count *= 2 => 3 * 2 = 6.
    assert count_divisors(12) == 6

def test_count_divisors_for_perfect_square():
    """
    FIX: Test count_divisors for a perfect square (e.g., 36 = 2^2 * 3^2).
    This tests the case where the remaining n after factorization is 1.
    Divisors of 36 are 9.
    """
    # 36 = 2^2 * 3^2.
    # i=2: n becomes 9, multiplicity=2. divisors_count = 3.
    # i=3: n becomes 1, multiplicity=2. divisors_count = 3 * 3 = 9.
    # Loop terminates as i=4, 4*4 > 1.
    # n=1. Returns 9.
    assert count_divisors(36) == 9

def test_count_divisors_for_large_number_with_multiple_factors():
    """
    FIX: Test count_divisors with a larger composite number to ensure robustness
    when multiple prime factors are involved and the square root check is effective.
    Test N = 100 = 2^2 * 5^2. Divisors = (2+1)*(2+1) = 9.
    """
    assert count_divisors(100) == 9