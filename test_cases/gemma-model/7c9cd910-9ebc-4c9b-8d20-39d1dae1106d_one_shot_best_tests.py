import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_values_small():
    """Test solution against known correct values provided in the docstring."""
    # FIX: This test verifies the known correct outputs from the docstring.
    assert solution(1000) == 76127
    assert solution(5000) == 1548136
    assert solution(10000) == 5736396
    assert solution(7) == 10

def test_solution_edge_case_n_equals_1():
    """Test the boundary condition where n=1. There are no primes below 1."""
    # FIX: The previous failure indicated an IndexError for negative/small inputs.
    # For n=1, the loop range(2, int(1**0.5) + 1) is range(2, 2), which is empty.
    # The final loop range(1) checks primality_list[0]. primality_list[0] is 1 (not 0).
    # The final loop range(1) checks primality_list[0]. primality_list[0] is 1 (not 0).
    # Wait, the logic is: primality_list[0]=1, primality_list[1]=1.
    # For n=1, primality_list size is 2.
    # Loop for primes: range(2, 2) -> empty.
    # Summation loop: range(1) -> i=0. primality_list[0] == 1 (not 0). sum_of_primes remains 0.
    assert solution(1) == 0

def test_solution_edge_case_n_equals_2():
    """Test the boundary condition where n=2. Primes below 2: none. Sum should be 0."""
    # FIX: Test n=2 explicitly. Sieve runs up to sqrt(2) ~ 1.41, so the outer loop range(2, 2) is empty.
    # Summation loop range(2): i=0, i=1. primality_list[0]=1, primality_list[1]=1. Sum remains 0.
    assert solution(2) == 0

def test_solution_edge_case_negative_n():
    """Test behavior for negative input n. Based on docstring, this should cause an IndexError."""
    # FIX: The docstring expects IndexError for negative n because range(n+1) fails for negative n,
    # or the sieve logic breaks. We expect the IndexError reported previously.
    with pytest.raises(IndexError):
        solution(-7)

def test_solution_non_integer_input_float():
    """Test behavior when a float is passed, expecting TypeError based on doctest."""
    # FIX: The doctest expects TypeError when a float is passed. We test this expectation.
    with pytest.raises(TypeError):
        solution(7.1)

def test_solution_non_integer_input_string():
    """Test behavior when a string is passed, expecting TypeError based on doctest."""
    # FIX: The doctest expects TypeError when a string is passed.
    with pytest.raises(TypeError):
        solution("seven")

def test_solution_boundary_condition_just_below_prime():
    """Test a value just below a prime number to ensure correct summation."""
    # FIX: This test ensures the summation logic correctly includes all primes up to n-1.
    # Primes below 11 (n=11): 2, 3, 5, 7. Sum = 17.
    assert solution(11) == 17

def test_solution_boundary_condition_just_above_prime():
    """Test a value just above a prime number to ensure correct summation."""
    # FIX: Test n=12. Primes below 12: 2, 3, 5, 7, 11. Sum = 28.
    assert solution(12) == 28

def test_solution_large_n_behavior():
    """Test a moderately large number to ensure the sieve and summation work correctly."""
    # FIX: This test ensures the large N behavior is correct, using a value smaller than 2M.
    # We rely on the known value for 10000, but test a slightly larger value to confirm logic flow.
    # Pr