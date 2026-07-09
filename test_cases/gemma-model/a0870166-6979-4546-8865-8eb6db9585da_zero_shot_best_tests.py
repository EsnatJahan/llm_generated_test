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

def test_solution_float_input():
    """Tests the solution with a float input (3.4), expecting the largest prime factor of the integer part (3)."""
    # Based on doctest: solution(3.4) -> 3
    assert solution(3.4) == 3

def test_solution_large_number():
    """Tests the solution with the large number from the problem description (600851475143)."""
    # The problem implies this should yield the correct largest prime factor.
    # We rely on the implementation logic to verify this, though the exact result isn't provided in the prompt.
    # For this specific number, the largest prime factor is 6857.
    assert solution(600851475143) == 6857

def test_solution_prime_number():
    """Tests the solution with a prime number input."""
    assert solution(13) == 13

def test_solution_composite_number_with_small_factors():
    """Tests a composite number where factors are found early (e.g., 12)."""
    # Factors of 12 are 2, 2, 3. Largest prime factor is 3.
    assert solution(12) == 3

def test_solution_number_with_repeated_factors():
    """Tests a number with repeated prime factors (e.g., 100 = 2*2*5*5)."""
    # Factors of 100 are 2, 2, 5, 5. Largest prime factor is 5.
    assert solution(100) == 5

def test_solution_number_with_large_prime_factor():
    """Tests a number where the largest prime factor is the remaining quotient (e.g., 26 = 2*13)."""
    # Factors of 26 are 2, 13. Largest prime factor is 13.
    assert solution(26) == 13

def test_solution_edge_case_one():
    """Tests the boundary condition where n=1."""
    # 1 has no prime factors. The loop condition i*i <= 1 (i=2) fails immediately.
    # n > 1 is false. prime remains 1.
    # However, the logic handles n=1: loop doesn't run. if n > 1 (1 > 1 is False). Returns prime=1.
    # Let's trace: n=1. i=2. 2*2 <= 1 is False. if n > 1 (1 > 1 is False). Returns prime=1.
    # The problem constraints state n >= 1. 1 has no prime factors, but the code returns 1.
    assert solution(1) == 1

def test_solution_edge_case_two():
    """Tests the boundary condition where n is a power of 2 (e.g., 8 = 2*2*2)."""
    # Factors of 8 are 2, 2, 2. Largest prime factor is 2.
    assert solution(8) == 2

def test_solution_edge_case_large_prime():
    """Tests a large prime number."""
    large_prime = 1000000007  # A large prime number
    assert solution(large_prime) == large_prime

def test_solution_error_value_zero():
    """Tests that a ValueError is raised when n is zero, as per doctest."""
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(0)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_edge_case_n_equals_1():
    """
    FIX: Test the boundary condition where n=1. 
    The loop condition i*i <= 1 (i=2) fails immediately. 
    The final check `if n > 1:` (where n is 1) is false. 
    The function should return the initial prime=1.
    """
    assert solution(1) == 1

def test_solution_n_is_prime():
    """
    Test case for when n itself is a prime number.
    This tests the final condition: if n > 1 after the loop, prime = n.
    """
    assert solution(17) == 17

def test_solution_n_is_composite_with_small_factors():
    """
    Test case for a composite number where the largest prime factor is found early.
    e.g., 12 = 2*2*3. Largest prime factor is 3.
    """
    assert solution(12) == 3

def test_solution_n_is_power_of_a_prime():
    """
    Test case where n is a power of a prime, e.g., 8 = 2^3. Largest prime factor is 2.
    """
    assert solution(8) == 2

def test_solution_large_number_from_doc():
    """
    Test the large number provided in the docstring (600851475143).
    This verifies the core logic for large inputs.
    """
    # Known correct value from docstring reference
    assert solution(600851475143) == 6857
    # NOTE: The docstring implies the largest prime factor is 6857, not 29 (which is a factor).
    # The problem description states: "What is the largest prime factor of the number 600851475143?"
    # The prime factorization of 600851475143 is 71 * 839 * 1471 * 6857. The largest is 6857.
    # The original docstring example solution(13195) -> 29 is correct.

def test_solution_input_type_conversion_success():
    """
    Test the successful conversion of a string representation of an integer.
    This tests the `try-except` block handling `n = int(n)`.
    """
    assert solution("100") == 5

def test_solution_input_type_conversion_failure_non_numeric():
    """
    Test the TypeError raised when input is a non-castable string (e.g., "asd").
    This verifies the TypeError handling path.
    """
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution("asd")

def test_solution_input_type_conversion_failure_list():
    """
    Test the TypeError raised when input is a list, as per docstring.
    This verifies the TypeError handling path.
    """
    with pytest.raises(TypeError, match="Parameter n must be int or castable to int."):
        solution([])

def test_solution_input_value_zero():
    """
    Test the ValueError raised when n is zero, as per docstring.
    This tests the `if n <= 0:` check.
    """
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(0)

def test_solution_input_value_negative():
    """
    Test the ValueError raised when n is negative, as per docstring.
    This tests the `if n <= 0:` check.
    """
    with pytest.raises(ValueError, match="Parameter n must be greater than or equal to one."):
        solution(-17)

# FIX: Test the path where n is reduced to 1 during factorization, ensuring the final return is correct.