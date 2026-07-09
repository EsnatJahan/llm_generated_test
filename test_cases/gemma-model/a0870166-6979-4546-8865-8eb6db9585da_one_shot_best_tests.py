import pytest
from source_module import solution

def test_solution_known_values_13195():
    """Tests the solution with the value 13195, expecting the largest prime factor 29."""
    assert solution(13195) == 29

def test_solution_known_values_10():
    """Tests the solution with the value 10, expecting the largest prime factor 5."""
    assert solution(10) == 5

def test_solution_known_values_17():
    """Tests the solution with the value 17, expecting the largest prime factor 17."""
    assert solution(17) == 17

def test_solution_known_values_float_input():
    """Tests the solution with a float input (3.4), expecting the largest prime factor of the integer part (3)."""
    # Based on doctest: >>> solution(3.4) -> 3
    assert solution(3.4) == 3

def test_solution_large_number():
    """Tests the solution with the large number from the problem description."""
    # 600851475143 = 71 * 8392302467
    # The largest prime factor is 8392302467 (if 71 is not prime, which it is)
    # Let's rely on the implementation logic or known factorization if available.
    # The implementation finds the largest prime factor.
    # 600851475143 = 71 * 8392302467. 8392302467 is prime.
    assert solution(600851475143) == 8392302467

def test_solution_prime_number():
    """Tests the solution when the input itself is a prime number."""
    assert solution(101) == 101

def test_solution_composite_number_with_small_factors():
    """Tests a composite number with small prime factors (e.g., 12)."""
    # 12 = 2^2 * 3. Largest prime factor is 3.
    assert solution(12) == 3

def test_solution_number_with_repeated_factors():
    """Tests a number with repeated prime factors (e.g., 100 = 2^2 * 5^2)."""
    # 100. Largest prime factor is 5.
    assert solution(100) == 5

def test_solution_edge_case_one():
    """Tests the boundary condition where n is 1."""
    # Based on logic: n=1. Loop condition i*i <= 1 fails immediately (i=2, 4 > 1).
    # n > 1 is false. Returns prime=1.
    # However, the function raises ValueError for n <= 0.
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(1)

def test_solution_edge_case_zero():
    """Tests the boundary condition where n is 0, expecting ValueError."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(0)

def test_solution_edge_case_negative():
    """Tests the boundary condition where n is negative, expecting ValueError."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(-17)

def test_solution_type_error_string():
    """Tests input validation for string input, expecting TypeError."""
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution("asd")

def test_solution_type_error_list():
    """Tests input validation for list input, expecting TypeError."""
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution([])

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_edge_case_one():
    """
    FIX: Test the boundary condition where n=1. The largest prime factor of 1 is undefined
    in the context of prime factorization, but the code logic should handle it.
    The loop condition i*i <= 1 (i=2) fails immediately. n=1 > 1 is False. Returns prime=1.
    Wait, the logic sets prime=1 initially. If n=1, it returns 1. Let's check the code:
    n=1. i=2. 2*2 <= 1 is False. if n > 1 (1 > 1 is False). Returns prime=1.
    This seems like a potential issue if 1 is not considered a prime factor.
    However, based on the implementation, 1 is returned for n=1.
    """
    assert solution(1) == 1

def test_solution_large_prime_number():
    """
    FIX: Test a large prime number to ensure the final check (if n > 1) correctly captures the number itself.
    """
    # FIX: Using a known large prime number.
    large_prime = 999983  # A large prime number
    assert solution(large_prime) == large_prime

def test_solution_large_composite_number_with_large_factor():
    """
    FIX: Test a large composite number where the largest prime factor is the remaining large factor after division.
    Test case: 1000000007 (which is prime) or a number with a large prime factor.
    Let's use a number whose largest prime factor is large.
    13195 = 5 * 7 * 13 * 29.
    Let's test a number where the largest factor is the final remaining n.
    Test case: 2 * 3 * 5 * 7 * 11 * 13 = 30030. Largest prime is 13.
    """
    assert solution(30030) == 13

def test_solution_number_with_repeated_factors():
    """
    FIX: Test a number with repeated prime factors to ensure the inner while loop correctly updates 'prime'
    and reduces 'n' completely before moving to the next potential factor 'i'.
    Test case: 12 = 2^2 * 3. Largest prime factor is 3.
    """
    assert solution(12) == 3

def test_solution_number_with_only_small_factors():
    """
    FIX: Test a number composed only of small primes (e.g., powers of 2).
    Test case: 32 = 2^5. Largest prime factor is 2.
    """
    assert solution(32) == 2

def test_solution_input_type_conversion_string_valid():
    """
    FIX: Test the successful conversion of a string representing an integer, as per doctest inference.
    """
    # FIX: Test string input that converts cleanly to an integer.
    assert solution("13195") == 29

def test_solution_input_type_conversion_float_valid():
    """
    FIX: Test the successful conversion of a float representing an integer, as per doctest inference.
    """
    # FIX: Test float input that represents an integer.
    assert solution(3.4) == 3

def test_solution_input_type_conversion_string_invalid():
    """
    FIX: Test invalid string input, expecting TypeError as per doctest.
    """
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution("asd")

def test_solution_input_type_conversion_none():
    """
    FIX: Test inputting None, expecting TypeError as per doctest inference.
    """
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution(None)

def test_solution_input_value_zero():
    """
    FIX: Test the boundary condition n=0, expecting ValueError as per doctest.
    """
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(0)