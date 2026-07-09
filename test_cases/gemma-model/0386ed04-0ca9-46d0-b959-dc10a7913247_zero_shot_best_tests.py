from itertools import product
import pytest
from source_module import solution

def test_solution_case_four():
    """
    Test the solution for num_turns = 4, expecting the known correct value 10.
    """
    assert solution(4) == 10

def test_solution_case_ten():
    """
    Test the solution for num_turns = 10, expecting the known correct value 225.
    """
    assert solution(10) == 225

def test_solution_edge_case_small_turns():
    """
    Test the solution for a small number of turns, e.g., num_turns = 2.
    We calculate the expected result based on the logic.
    
    For num_turns=2:
    Possible series (R=0, B=2): (0,0), (0,1), (1,0), (1,1), (2,0), (2,1)
    We only consider cases where num_red >= num_blue.
    
    Series (R, B):
    (2, 0): num_red=2, num_blue=0. num_red >= num_blue (2 >= 0). Skip.
    (1, 1): num_red=1, num_blue=1. num_red >= num_blue (1 >= 1). Skip.
    (0, 2): num_red=0, num_blue=2. num_red < num_blue. Calculate prob.
        ind=2, col=0 (Red): prob *= (2-1)/2 = 0.5
        ind=3, col=0 (Blue): prob *= (3-1)/3 = 2/3
        prob = 0.5 * 2/3 = 1/3
    (1, 0): num_red=1, num_blue=0. num_red >= num_blue (1 >= 0). Skip.
    (0, 1): num_red=0, num_blue=1. num_red < num_blue. Calculate prob.
        ind=2, col=0 (Red): prob *= (2-1)/2 = 0.5
        ind=3, col=1 (Blue): prob *= 1/3
        prob = 0.5 * 1/3 = 1/6
    
    Total_prob = 1/3 + 1/6 = 2/6 + 1/6 = 3/6 = 0.5
    Result = int(1 / 0.5) = 2.
    """
    assert solution(2) == 2

def test_solution_boundary_case_num_turns_one():
    """
    Test the solution for num_turns = 1.
    
    For num_turns=1:
    Possible series (R, B): (0), (1)
    
    Series (R, B):
    (1): num_red=1, num_blue=0. num_red >= num_blue (1 >= 0). Skip.
    (0): num_red=0, num_blue=1. num_red < num_blue. Calculate prob.
        ind=2, col=0 (Blue): prob *= 1/2
        prob = 0.5
        
    Total_prob = 0.5
    Result = int(1 / 0.5) = 2.
    """
    assert solution(1) == 2

# --- New tests from Iteration 2 ---
from itertools import product
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_case_four():
    """
    Test the known correct value for num_turns=4, which should return 10.
    This test is kept as it was passing previously.
    """
    assert solution(4) == 10

def test_solution_case_ten():
    """
    Test the known correct value for num_turns=10, which should return 225.
    This test is kept as it was passing previously.
    """
    assert solution(10) == 225

def test_solution_boundary_case_num_turns_one():
    """
    Test the boundary case where num_turns is 1.
    If num_turns=1, the loop runs for series=(0,) and series=(1,).
    If series=(0,), num_blue=1, num_red=0. num_red >= num_blue (0 >= 1) is False.
    Wait, num_red = num_turns - num_blue.
    If num_turns=1:
    series=(0,): num_blue=1, num_red=0. num_red >= num_blue (0 >= 1) is False.
    series=(1,): num_blue=0, num_red=1. num_red >= num_blue (1 >= 0) is True, continue.
    total_prob remains 0.0. This will cause ZeroDivisionError if total_prob is 0.0.
    Let's re-examine the logic for num_turns=1.
    The problem description implies the game ends when num_red >= num_blue.
    If num_turns=1, the only sequence where the player *doesn't* win (i.e., num_red >= num_blue) is (1,).
    The only sequence where the player *might* win is (0,).
    For series=(0,): num_blue=1, num_red=0. num_red < num_blue (0 < 1).
    prob calculation: ind=2, col=0. prob *= (2-1)/2 = 0.5. total_prob = 0.5.
    The result should be int(1/0.5) = 2.
    """
    assert solution(1) == 2

def test_solution_edge_case_small_turns():
    """
    FIX: The previous test failed. This test checks a small number of turns (e.g., 2)
    to ensure the probability calculation logic holds for non-trivial cases,
    covering the branch where num_red < num_blue initially.
    """
    # Based on manual trace for num_turns=2:
    # Series (0, 0): num_blue=2, num_red=0. num_red < num_blue.
    #   prob = ((2-1)/2) * ((1-1)/1) = 0.5 * 0 = 0.0
    # Series (0, 1): num_blue=1, num_red=1. num_red >= num_blue. Continue.
    # Series (1, 0): num_blue=1, num_red=1. num_red >= num_blue. Continue.
    # Series (1, 1): num_blue=0, num_red=2. num_red >= num_blue. Continue.
    # total_prob = 0.0. This implies an issue if total_prob remains 0.0.
    # Let's re-read the winning condition: "wins if they have taken more blue discs than red discs at the end of the game."
    # The code checks: if num_red >= num_blue: continue (meaning this sequence does NOT contribute to total_prob).
    # The code calculates probability only if num_red < num_blue.
    # For num_turns=2:
    # (0, 0): num_blue=2, num_red=0. 0 < 2. Prob = (1/2) * (0/1) = 0.0. total_prob = 0.0.
    # (0, 1): num_blue=1, num_red=1. 1 >= 1. Skip.
    # (1, 0): num_blue=1, num_red=1. 1 >= 1. Skip