import pytest
from source_module import solution

def test_solution_with_doctest_1000():
    """Tests solution(1000) against the known value from the doctest."""
    assert solution(1000) == 1366

def test_solution_with_doctest_50():
    """Tests solution(50) against the known value from the doctest."""
    assert solution(50) == 76

def test_solution_with_doctest_20():
    """Tests solution(20) against the known value from the doctest."""
    assert solution(20) == 31

def test_solution_with_doctest_15():
    """Tests solution(15) against the known value from the doctest."""
    assert solution(15) == 26

def test_solution_base_case_power_1():
    """Tests the function for a small power, 2^1 = 2. Sum of digits should be 2."""
    # 2^1 = 2. Sum of digits = 2.
    assert solution(1) == 2

def test_solution_small_power_power_2():
    """Tests the function for power 2, 2^2 = 4. Sum of digits should be 4."""
    # 2^2 = 4. Sum of digits = 4.
    assert solution(2) == 4

def test_solution_power_3():
    """Tests the function for power 3, 2^3 = 8. Sum of digits should be 8."""
    # 2^3 = 8. Sum of digits = 8.
    assert solution(3) == 8

def test_solution_power_4():
    """Tests the function for power 4, 2^4 = 16. Sum of digits should be 1 + 6 = 7."""
    # 2^4 = 16. Sum of digits = 7.
    assert solution(4) == 7

def test_solution_power_10():
    """Tests the function for power 10, 2^10 = 1024. Sum of digits should be 1 + 0 + 2 + 4 = 7."""
    # 2^10 = 1024. Sum of digits = 7.
    assert solution(10) == 7

def test_solution_power_11():
    """Tests the function for power 11, 2^11 = 2048. Sum of digits should be 2 + 0 + 4 + 8 = 14."""
    # 2^11 = 2048. Sum of digits = 14.
    assert solution(11) == 14

def test_solution_power_12():
    """Tests the function for power 12, 2^12 = 4096. Sum of digits should be 4 + 0 + 9 + 6 = 19."""
    # 2^12 = 4096. Sum of digits = 19.
    assert solution(12) == 19

def test_solution_large_power_boundary():
    """Tests a moderately large power to ensure the digit summation logic holds."""
    # 2^30 = 1073741824. Sum = 1+0+7+3+7+4+1+8+2+4 = 37.
    assert solution(30) == 37

def test_solution_power_edge_case_zero():
    """Tests the function with power 0, 2^0 = 1. Sum of digits should be 1."""
    # 2^0 = 1. Sum of digits = 1.
    assert solution(0) == 1