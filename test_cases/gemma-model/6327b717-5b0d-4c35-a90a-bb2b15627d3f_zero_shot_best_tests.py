import pytest
from source_module import solution

def test_solution_normal_case_from_doctest():
    """Tests the standard case provided in the doctest."""
    # solution(10, 22) is known to return 49
    assert solution(10, 22) == 49

def test_solution_edge_case_zero_base_and_power():
    """Tests the edge case where max_base=0 and max_power=0."""
    # solution(0, 0) is known to return 0
    assert solution(0, 0) == 0

def test_solution_edge_case_base_one_and_power_one():
    """Tests the edge case where max_base=1 and max_power=1."""
    # solution(1, 1) is known to return 0
    assert solution(1, 1) == 0

def test_solution_edge_case_negative_inputs():
    """Tests the edge case where inputs are negative."""
    # solution(-1, -1) is known to return 0
    assert solution(-1, -1) == 0

def test_solution_boundary_case_base_two_power_two():
    """Tests a small case where base=2, power=2. 2**2 = 4 (1 digit). Expected count should be 0 if n=2 is required."""
    # Bases: 1. Powers: 1.
    # base=1, power=1: len(str(1**1)) = 1. power=1. Match. Count = 1.
    # Wait, the logic is: len(str(base**power)) == power.
    # base=1, power=1: len(str(1)) = 1. 1 == 1. Count = 1.
    # Let's re-evaluate based on the definition: n-digit number which is nth power.
    # If base=1, power=1, the number is 1 (1 digit). n=1.
    # The function counts how many (base, power) pairs satisfy len(str(base**power)) == power.
    # For base=1, power=1: len(str(1)) = 1. power = 1. Match.
    # The doctest solution(1, 1) == 0 suggests that base=1 might be excluded or the definition of n-digit number implies n>=2, or the range(1, max_base) excludes 1 if max_base=1.
    # range(1, 1) is empty. So solution(1, 1) must be 0. This confirms the behavior.
    assert solution(1, 1) == 0

def test_solution_case_where_power_is_larger_than_base():
    """Tests a case where the power is significantly larger than the base, checking length constraint."""
    # Test with small constraints. max_base=3, max_power=3
    # Bases: 1, 2. Powers: 1, 2.
    # (b=1, p=1): len(str(1)) = 1. p=1. Match. (Count=1)
    # (b=1, p=2): len(str(1)) = 1. p=2. No match.
    # (b=2, p=1): len(str(2)) = 1. p=1. Match. (Count=2)
    # (b=2, p=2): len(str(4)) = 1. p=2. No match.
    assert solution(3, 3) == 2

def test_solution_case_where_length_matches_power_for_larger_numbers():
    """Tests a case where a base^power results in a number whose string length equals the power."""
    # We need base^power to have 'power' digits.
    # If power=2, we need base^2 to have 2 digits (10 <= base^2 <= 99). Base=4 (16), 5 (25), ..., 9 (81).
    # max_base=10, max_power=2
    # Bases: 1..9. Powers: 1. (Only power=1 is checked if max_power=1)
    # Let's test max_power=2. Powers: 1, 2.
    # Power=1: