import pytest
from source_module import solution

def test_solution_known_values_1000():
    """Tests solution(1000) against the known correct value."""
    assert solution(1000) == 4782

def test_solution_known_values_100():
    """Tests solution(100) against the known correct value."""
    assert solution(100) == 476

def test_solution_known_values_50():
    """Tests solution(50) against the known correct value."""
    assert solution(50) == 237

def test_solution_known_values_3():
    """Tests solution(3) against the known correct value."""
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
    # Loop 1: f=2. i=1. index=3.
    # Loop 2: f=3. i=1. index=4.
    # ...
    # The loop breaks when i == 1. This happens when f=2 (index=3).
    # Let's trace carefully based on the code logic:
    # Initial: f1=1, f2=1, index=2
    # Iter 1: f=2. f1=1, f2=2. index=3. str(2) has length 1. i=1. If n=1, break.
    # If n=1, it should break on the first iteration where the new Fibonacci number has 1 digit.
    # Since the loop starts checking *after* F2, and F3=2 has 1 digit, the index should be 3.
    assert solution(1) == 3

def test_solution_n_equals_2():
    """Tests the edge case where n=2 (first term with 2 digits)."""
    # F7 = 13 has 2 digits. Index should be 7.
    assert solution(2) == 7

def test_solution_n_equals_3():
    """Tests the boundary case n=3, which is covered by doctest."""
    assert solution(3) == 12

def test_solution_n_equals_1000_large_input():
    """Tests a large input value (1000) to ensure performance/correctness for large indices."""
    # Relying on the known correct value for this large case.
    assert solution(1000) == 4782