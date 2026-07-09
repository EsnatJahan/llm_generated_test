import pytest
from source_module import solution

def test_solution_small_n_from_doctest():
    """Tests the solution function with n=14, matching the provided doctest."""
    assert solution(14) == 2

def test_solution_medium_n_from_doctest():
    """Tests the solution function with n=100, matching the provided doctest."""
    assert solution(100) == 15

def test_solution_large_n_from_doctest():
    """Tests the solution function with n=10000, matching the provided doctest."""
    assert solution(10000) == 1508

def test_solution_n_equals_1():
    """Tests the solution function for the smallest valid input n=1."""
    # Expansion 1: prev_n=1, prev_d=1. num = 1 + 2*1 = 3, den = 1 + 1 = 2. len(str(3)) > len(str(2)) (1 > 1) is False.
    assert solution(1) == 0

def test_solution_n_equals_2():
    """Tests the solution function for n=2."""
    # i=1: num=3, den=2. len(3) > len(2) is False. prev_n=3, prev_d=2
    # i=2: num=3 + 2*2 = 7, den = 3 + 2 = 5. len(7) > len(5) is False. prev_n=7, prev_d=5
    assert solution(2) == 0

def test_solution_n_equals_3():
    """Tests the solution function for n=3."""
    # i=1: num=3, den=2. False. prev_n=3, prev_d=2
    # i=2: num=7, den=5. False. prev_n=7, prev_d=5
    # i=3: num=7 + 2*5 = 17, den = 7 + 5 = 12. len(17) > len(12) (2 > 2) is False. prev_n=17, prev_d=12
    assert solution(3) == 0

def test_solution_n_equals_4():
    """Tests the solution function for n=4."""
    # i=1: (3, 2)
    # i=2: (7, 5)
    # i=3: (17, 12)
    # i=4: num=17 + 2*12 = 41, den = 17 + 12 = 29. len(41) > len(29) (2 > 2) is False.
    assert solution(4) == 0

def test_solution_n_to_find_first_case():
    """Tests for the smallest n where the condition is met (based on problem description)."""
    # The problem description implies the first case where len(num) > len(den) occurs later.
    # Let's trace until we find the first success.
    # i=5: prev_n=41, prev_d=29. num = 41 + 2*29 = 99, den = 41 + 29 = 70. len(99) > len(70) (2 > 2) is False.
    # i=6: prev_n=99, prev_d=70. num = 99 + 2*70 = 239, den = 99 + 70 = 169. len(239) > len(169) (3 > 3) is False.
    # i=7: prev_n=239, prev_d=169. num = 239 + 2*169 = 577, den = 239 + 169 = 408. len(577) > len(408) (3 > 3) is False.
    # i=8: prev_n=577, prev_d=408. num = 577 + 2*408 = 1393, den = 57