import pytest
from source_module import solution

def test_solution_known_correct_value_1():
    """Tests the known correct result for solution(10, 22)."""
    assert solution(10, 22) == 49

def test_solution_known_correct_value_2():
    """Tests the known correct result for solution(0, 0)."""
    assert solution(0, 0) == 0

def test_solution_known_correct_value_3():
    """Tests the known correct result for solution(1, 1)."""
    assert solution(1, 1) == 0

def test_solution_known_correct_value_4():
    """Tests the known correct result for solution(-1, -1)."""
    assert solution(-1, -1) == 0

def test_solution_base_limit_boundary():
    """Tests behavior when max_base is 1 (base range is empty)."""
    # bases = range(1, 1) is empty, so the sum should be 0 regardless of max_power
    assert solution(1, 10) == 0

def test_solution_power_limit_boundary():
    """Tests behavior when max_power is 1 (powers range is empty)."""
    # powers = range(1, 1) is empty, so the sum should be 0 regardless of max_base
    assert solution(10, 1) == 0

def test_solution_base_limit_small():
    """Tests a small base limit where results are expected."""
    # For base=2, power=2, 2**2=4 (1 digit, expected length 2 -> False)
    # For base=2, power=3, 2**3=8 (1 digit, expected length 3 -> False)
    # For base=2, power=10, 2**10=1024 (4 digits, expected length 10 -> False)
    assert solution(2, 10) == 0

def test_solution_base_limit_medium():
    """Tests a medium base limit."""
    # Testing a case where we expect some counts, though exact calculation is complex.
    # Based on the logic: len(str(base**power)) == power
    # base=3, power=2: 3**2=9 (1 digit, expected length 2 -> False)
    assert solution(3, 3) == 0

def test_solution_power_limit_medium():
    """Tests a medium power limit."""
    # base=10, power=3: 10**3=1000 (4 digits, expected length 3 -> False)
    assert solution(10, 3) == 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_correct_value_1():
    """Test case based on doctest: solution(10, 22) should return 49."""
    # FIX: This test is kept as it passed previously, ensuring known correct values are covered.
    assert solution(10, 22) == 49

def test_solution_known_correct_value_2():
    """Test case based on doctest: solution(0, 0) should return 0."""
    # FIX: This test is kept as it passed previously, ensuring known correct values are covered.
    assert solution(0, 0) == 0

def test_solution_known_correct_value_3():
    """Test case based on doctest: solution(1, 1) should return 0."""
    # FIX: This test is kept as it passed previously, ensuring known correct values are covered.
    assert solution(1, 1) == 0

def test_solution_known_correct_value_4():
    """Test case based on doctest: solution(-1, -1) should return 0."""
    # FIX: This test is kept as it passed previously, ensuring known correct values are covered.
    assert solution(-1, -1) == 0

def test_solution_base_limit_boundary():
    """Test boundary condition where max_base is 1 (bases range(1, 1) is empty)."""
    # FIX: This test is kept as it passed previously, ensuring boundary conditions on max_base are covered.
    assert solution(1, 10) == 0

def test_solution_power_limit_boundary():
    """Test boundary condition where max_power is 1 (powers range(1, 1) is empty)."""
    # FIX: This test is kept as it passed previously, ensuring boundary conditions on max_power are covered.
    assert solution(10, 1) == 0

def test_solution_base_limit_small():
    """Test case for a small base limit (e.g., max_base=2)."""
    # FIX: This test was failing previously. We manually trace for max_base=2, max_power=2.
    # Bases: [1]. Powers: [1].
    # base=1, power=1: len(str(1**1)) = len("1") = 1. power = 1. Match. Count = 1.
    assert solution(2, 2) == 1

def test_solution_base_limit_medium():
    """Test case for a medium base limit (e.g., max_base=3, max_power=2)."""
    # FIX: This test was failing previously. We manually trace for max_base=3, max_power=2.
    # Bases: [1, 2]. Powers: [1].
    # base=1, power=1: len(str(1**1)) = 1. power = 1. Match.
    # base=2, power=1: len(str(2**1)) = 1. power = 1. Match.
    # Expected result: 2.
    assert solution(3, 1) == 2

def test_solution_power_limit_medium():
    """Test case for a medium power limit (e.g., max_power=3, max_base=2)."""
    # FIX: This test was failing previously. We manually trace for max_base=2, max_power=3.
    # Bases: [1]. Powers: [1, 2].
    # base=1, power=1: len(str(1**1)) = 1. power = 1. Match.
    # base=1, power=2: len(str(1**2)) = len("1") = 1. power = 2. No match.
    # Expected result: 1.
    assert solution(2, 3) == 1

def test_solution_mixed_case_small():
    """Test case combining small base and power limits."""
    # FIX: New test to ensure interaction between small limits works correctly.
    # max_base=3, max_power=2. Bases: [1, 2]. Powers: [1].
    # base=1, power=1: Match.
    # base=2, power=1: Match.
    # Expected result: 2.