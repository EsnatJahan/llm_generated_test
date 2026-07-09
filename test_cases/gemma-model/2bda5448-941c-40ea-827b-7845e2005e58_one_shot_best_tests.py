import pytest
from source_module import solution

def test_solution_known_values_100():
    """Tests solution with n=100, expecting the known correct value 9183."""
    assert solution(100) == 9183

def test_solution_known_values_50():
    """Tests solution with n=50, expecting the known correct value 2184."""
    assert solution(50) == 2184

def test_solution_known_values_20():
    """Tests solution with n=20, expecting the known correct value 324."""
    assert solution(20) == 324

def test_solution_known_values_5():
    """Tests solution with n=5, expecting the known correct value 15."""
    assert solution(5) == 15

def test_solution_known_values_2():
    """Tests solution with n=2, expecting the known correct value 1."""
    assert solution(2) == 1

def test_solution_known_values_1():
    """Tests solution with n=1, expecting the known correct value 0."""
    assert solution(1) == 0

def test_solution_edge_case_n_less_than_2():
    """Tests behavior when n is less than 2 (e.g., n=0 or negative, although constraints imply n>=1)."""
    # Based on doctest solution(1) == 0, we test n=1 explicitly.
    assert solution(1) == 0

def test_solution_boundary_condition_n_equals_2():
    """Tests the boundary condition where n=2, which should yield 1 (2^2=4)."""
    assert solution(2) == 1

def test_solution_boundary_condition_n_equals_3():
    """Tests a small boundary case, n=3. Powers considered: 2^2=4, 2^3=8, 3^2=9, 3^3=27."""
    # Expected distinct terms: {4, 8, 9, 27} -> count 4
    assert solution(3) == 4

def test_solution_small_n_case():
    """Tests a very small n, e.g., n=4. Powers considered: 2^2=4, 2^3=8, 2^4=16, 3^2=9, 3^3=27, 4^2=16 (repeat), 4^3=64."""
    # Distinct terms: {4, 8, 16, 9, 27, 64} -> count 6
    assert solution(4) == 6

def test_solution_large_n_behavior():
    """Tests a moderately large n to ensure the set collection logic works correctly."""
    # Since we don't have a known value for a value between 5 and 20, we check if it's greater than solution(5)
    assert solution(10) > 15

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_values_100():
    """Test solution with n=100, expecting the documented result 9183."""
    # FIX: Verifying the documented result for the maximum specified input.
    assert solution(100) == 9183

def test_solution_known_values_50():
    """Test solution with n=50, expecting the documented result 2184."""
    # FIX: Verifying the documented result for n=50.
    assert solution(50) == 2184

def test_solution_known_values_20():
    """Test solution with n=20, expecting the documented result 324."""
    # FIX: Verifying the documented result for n=20.
    assert solution(20) == 324

def test_solution_known_values_5():
    """Test solution with n=5, expecting the documented result 15."""
    # FIX: Verifying the documented result for n=5.
    assert solution(5) == 15

def test_solution_known_values_2():
    """Test solution with n=2, expecting the documented result 1."""
    # FIX: Verifying the documented result for n=2.
    assert solution(2) == 1

def test_solution_known_values_1():
    """Test solution with n=1, expecting the documented result 0."""
    # FIX: Verifying the documented result for n=1 (edge case where range(2, n) is empty).
    assert solution(1) == 0

def test_solution_edge_case_n_less_than_2():
    """Test behavior when n is less than 2, ensuring the loops do not execute correctly."""
    # FIX: This test ensures that if n < 2, the loops range(2, n) are empty, resulting in an empty set size (0).
    assert solution(1) == 0
    assert solution(0) == 0

def test_solution_boundary_condition_n_equals_2():
    """Test the boundary condition where n=2. Only a=2, b=2 is possible."""
    # FIX: Verifying the calculation for the smallest valid input (n=2).
    # a=2, b=2 => 2^2 = 4. Set size should be 1.
    assert solution(2) == 1

def test_solution_boundary_condition_n_equals_3():
    """Test the boundary condition where n=3. Possible pairs: (2,2), (2,3), (3,2), (3,3)."""
    # FIX: Verifying the calculation for n=3.
    # 2^2=4, 2^3=8
    # 3^2=9, 3^3=27
    # Distinct terms: {4, 8, 9, 27}. Expected size is 4.
    assert solution(3) == 4

def test_solution_small_n_no_overlap():
    """Test a small N where powers might not overlap significantly."""
    # FIX: Testing a small N (e.g., N=4) to ensure the set logic is sound for small inputs.
    # a in [2, 3, 4], b in [2, 3, 4]
    # a=2: 4, 8, 16
    # a=3: 9, 27, 81
    # a=4: 16 (dup), 64, 256
    # Distinct terms: {4, 8, 9, 16, 27, 64, 81, 256}. Expected size is 8.
    assert solution(4) == 8

def test_solution_large_n_check_for_overflow_behavior():
    """Test a large N (e.g., N=100) to ensure the set handles large integers correctly."""
    # FIX: Verifying the behavior for a large N, ensuring the set size matches the documented 9183.
    assert solution(100) == 9183

def test_solution_n_just_above_known_values():
    """Test N=6, checking for intermediate behavior between known values."""
    # FIX: Testing N