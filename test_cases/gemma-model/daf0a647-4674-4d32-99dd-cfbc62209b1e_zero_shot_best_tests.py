import pytest
from source_module import solution
import numpy as np

def test_solution_small_limit_10():
    """Tests the solution for a small limit (10) based on doctest."""
    expected_result = 31
    assert solution(10) == expected_result

def test_solution_small_limit_100():
    """Tests the solution for a medium limit (100) based on doctest."""
    expected_result = 3043
    assert solution(100) == expected_result

def test_solution_medium_limit_1000():
    """Tests the solution for a larger limit (1000) based on doctest."""
    expected_result = 304191
    assert solution(1000) == expected_result

def test_solution_limit_1():
    """Tests the solution for the smallest valid limit (1)."""
    # The loop starts at i=2, so phi array initialization is [-1, 0, 1, 2, ..., limit-1]
    # The sum is taken from index 2 to limit.
    # For limit=1, the slice [2:2] is empty, sum should be 0.
    assert solution(1) == 0

def test_solution_limit_2():
    """Tests the solution for limit 2."""
    # phi initialized: [-1, 0, 1] (for limit=2)
    # Loop runs for i=2. phi[2] is 1. phi[2] == 2-1 (1 == 1) is True.
    # ind = np.arange(4, 3, 2) -> empty range.
    # Returns sum(phi[2:3]) = phi[2] = 1.
    assert solution(2) == 1

def test_solution_limit_3():
    """Tests the solution for limit 3."""
    # phi initialized: [-1, 0, 1, 2] (for limit=3)
    # i=2: phi[2]=1. phi[2]==1. ind = np.arange(4, 4, 2) -> empty range. phi remains [-1, 0, 1, 2]
    # i=3: phi[3]=2. phi[3]==2. ind = np.arange(6, 4, 3) -> empty range. phi remains [-1, 0, 1, 2]
    # Returns sum(phi[2:4]) = phi[2] + phi[3] = 1 + 2 = 3.
    assert solution(3) == 3

def test_solution_limit_4():
    """Tests the solution for limit 4."""
    # phi initialized: [-1, 0, 1, 2, 3] (for limit=4)
    # i=2: phi[2]=1. phi[2]==1. ind = np.arange(4, 5, 2) -> [4]. phi[4] -= phi[4]//2 => 3 - 3//2 = 3 - 1 = 2.
    # phi is now [-1, 0, 1, 2, 2]
    # i=3: phi[3]=2. phi[3]!=2. Skip.
    # i=4: phi[4]=2. phi[4]!=3. Skip.
    # Returns sum(phi[2:5]) = phi[2] + phi[3] + phi[4] = 1 + 2 + 2 = 5.
    assert solution(4) == 5

def test_solution_limit_8():
    """Tests the solution for limit 8, covering a boundary case mentioned in the problem description."""
    # Based on the problem description, the set size for d<=8 is 21.
    # The function calculates sum(phi(n) for 2 <= n <= limit).
    # For limit=8, we expect sum(phi(n) for n=2..8).
    # phi(2)=1, phi(3)=2, phi(4)=2, phi(5)=4, phi(6)=2, phi(7)=6, phi(8)=4.
    # Sum = 1 + 2 + 2 + 4 + 2 + 6 + 4 = 21.
    expected_result = 21