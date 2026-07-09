import pytest
from math import factorial
from source_module import solution

def test_solution_known_values_25():
    """Tests solution for n=25 against the known correct value."""
    expected = 126410606437752
    assert solution(25) == expected

def test_solution_known_values_23():
    """Tests solution for n=23 against the known correct value."""
    expected = 8233430727600
    assert solution(23) == expected

def test_solution_known_values_20():
    """Tests solution for n=20 against the known correct value."""
    expected = 137846528820
    assert solution(20) == expected

def test_solution_known_values_15():
    """Tests solution for n=15 against the known correct value."""
    expected = 155117520
    assert solution(15) == expected

def test_solution_edge_case_n_1():
    """Tests the edge case where n=1."""
    # Based on doctest: solution(1) == 2
    assert solution(1) == 2

def test_solution_boundary_case_n_2():
    """Tests a small boundary case n=2."""
    # For n=2, n=2*2=4, k=2. factorial(4)/(factorial(2)*factorial(2)) = 24/(2*2) = 6
    assert solution(2) == 6

def test_solution_boundary_case_n_3():
    """Tests a small boundary case n=3."""
    # For n=3, n=2*3=6, k=3. factorial(6)/(factorial(3)*factorial(3)) = 720/(6*6) = 20
    assert solution(3) == 20

def test_solution_large_input_behavior():
    """Tests behavior with a slightly larger input not explicitly documented."""
    # Test n=4. n=8, k=4. factorial(8)/(factorial(4)*factorial(4)) = 40320 / (24 * 24) = 70
    assert solution(4) == 70