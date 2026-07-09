import pytest
from math import factorial
from source_module import solution

def test_solution_base_case_n_1():
    """Tests the solution for the smallest input n=1, expecting 2 based on doctest."""
    # solution(1) -> n becomes 2, k becomes 1. factorial(2) / (factorial(1) * factorial(1)) = 2 / (1 * 1) = 2
    assert solution(1) == 2

def test_solution_small_odd_n():
    """Tests a small odd input n=3. n becomes 6, k becomes 3. Should be C(6, 3) = 20."""
    # n=3 -> n_internal=6, k=3. factorial(6) / (factorial(3) * factorial(3)) = 720 / (6 * 6) = 720 / 36 = 20
    assert solution(3) == 20

def test_solution_small_even_n():
    """Tests a small even input n=2. n becomes 4, k becomes 2. Should be C(4, 2) = 6."""
    # n=2 -> n_internal=4, k=2. factorial(4) / (factorial(2) * factorial(2)) = 24 / (2 * 2) = 6
    assert solution(2) == 6

def test_solution_known_value_n_15():
    """Tests solution for n=15 using the known correct value."""
    expected = 155117520
    assert solution(15) == expected

def test_solution_known_value_n_20():
    """Tests solution for n=20 using the known correct value."""
    expected = 137846528820
    assert solution(20) == expected

def test_solution_known_value_n_23():
    """Tests solution for n=23 using the known correct value."""
    expected = 8233430727600
    assert solution(23) == expected

def test_solution_known_value_n_25():
    """Tests solution for n=25 using the known correct value."""
    expected = 126410606437752
    assert solution(25) == expected

def test_solution_large_input_n_10():
    """Tests a moderately larger input n=10. n becomes 20, k becomes 10. Should be C(20, 10)."""
    # C(20, 10) = 184756
    assert solution(10) == 184756

def test_solution_input_n_4():
    """Tests input n=4. n becomes 8, k becomes 4. Should be C(8, 4) = 70."""
    # C(8, 4) = 70
    assert solution(4) == 70

def test_solution_input_n_5():
    """Tests input n=5. n becomes 10, k becomes 5. Should be C(10, 5) = 252."""
    # C(10, 5) = 252
    assert solution(5) == 252