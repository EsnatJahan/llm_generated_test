import pytest
from source_module import solution


def test_solution_known_values_1000_digits():
    """Tests solution with the known value for n=1000 digits."""
    assert solution(1000) == 4782

def test_solution_known_values_100_digits():
    """Tests solution with the known value for n=100 digits."""
    assert solution(100) == 476

def test_solution_known_values_50_digits():
    """Tests solution with the known value for n=50 digits."""
    assert solution(50) == 237

def test_solution_known_values_3_digits():
    """Tests solution with the known value for n=3 digits."""
    assert solution(3) == 12

def test_solution_small_n_boundary():
    """Tests a small input value (n=2) to check sequence progression."""
    # F1=1 (1 digit), F2=1 (1 digit), F3=2 (1 digit), F4=3 (1 digit), F5=5 (1 digit), F6=8 (1 digit), F7=13 (2 digits)
    # The first term with 2 digits is F7, index 7.
    assert solution(2) == 7

def test_solution_n_equals_1():
    """Tests the edge case where n=1 (first term with 1 digit)."""
    # F1=1 has 1 digit. The loop starts checking after F2.
    # Initial state: f1=1, f2=1, index=2.
    # Iteration 1: f=2. i=1. index=3.
    # Iteration 2: f=3. i=1. index=4.
    # ...
    # The loop breaks when i=1. This means the first term checked (F3=2) has 1 digit.
    # Let's trace carefully:
    # Start: f1=1, f2=1, index=2
    # Loop 1: f=2. f1=1, f2=2. index=3. str(2) length is 1. i=1.
    # Loop 2: f=3. f1=2, f2=3. index=4. str(3) length is 1. i=2.
    # ...
    # The loop will continue until i reaches n=1.
    # If n=1, the loop should break immediately if the first calculated 'f' has 1 digit.
    # The loop condition is `if i == n: break`.
    # If n=1:
    # Start: f1=1, f2=1, index=2
    # Loop 1: f=2. f1=1, f2=2. index=3. i=1. if 1 == 1: break. Return index=3.
    assert solution(1) == 3

def test_solution_n_equals_2():
    """Tests the edge case where n=2 (first term with 2 digits)."""
    # F7 = 13 (2 digits). Expected index is 7.
    assert solution(2) == 7

def test_solution_n_equals_4():
    """Tests a small intermediate value (n=4)."""
    # F12 = 144 (3 digits). F13 = 233 (3 digits). F14 = 377 (3 digits). F15 = 610 (3 digits). F16 = 987 (3 digits). F17 = 1597 (4 digits). Expected index 17.
    assert solution(4) == 17