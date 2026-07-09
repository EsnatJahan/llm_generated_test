import pytest
from source_module import solution

def test_solution_small_n_known_value():
    """Tests the solution for n=10, which is known to return 6."""
    assert solution(10) == 6

def test_solution_medium_n_known_value():
    """Tests the solution for n=100, which is known to return 30."""
    assert solution(100) == 30

def test_solution_large_n_known_value():
    """Tests the solution for n=9973, which is known to return 2310."""
    assert solution(9973) == 2310

def test_solution_edge_case_n_one():
    """Tests the solution for the smallest valid input n=1."""
    # phi[1] is initialized to 1.
    # For n=1:
    # phi = [0, 1] (size 2)
    # Loop for number in range(2, 2) does not run.
    # answer starts at 1.
    # number=1: 1/phi[1] = 1/1 = 1.
    # number=2: 2/phi[2] (phi[2] is 1 initially, but the loop logic is complex)
    # Let's trace n=1:
    # phi = [0, 1]
    # answer = 1
    # number=1: 1/phi[1] = 1/1 = 1. (1/phi[1] is not less than answer/phi[answer] which is 1/1=1)
    # number=2: range(2, 2) is empty. phi[2] is 2 (default initialization for range(n+1) if n=1, phi size is 2, indices 0, 1).
    # Wait, phi = list(range(n + 1)) -> phi = [0, 1] for n=1.
    # The loop for phi calculation runs from number=2 to 1. It doesn't run.
    # answer = 1.
    # number=1: 1/phi[1] = 1/1 = 1. (1 < 1 is False) answer remains 1.
    # The function returns 1.
    assert solution(1) == 1

def test_solution_edge_case_n_two():
    """Tests the solution for n=2."""
    # n=2. phi = [0, 1, 2]
    # number=2: phi[2] == 2. phi[2] becomes 1.
    # multiple in range(4, 3) is empty.
    # answer = 1.
    # number=1: 1/phi[1] = 1/1 = 1. (1 < 1 is False) answer remains 1.
    # number=2: 2/phi[2] = 2/1 = 2. (1 < 2 is True) answer becomes 2.
    assert solution(2) == 2

def test_solution_edge_case_n_three():
    """Tests the solution for n=3."""
    # n=3. phi = [0, 1, 2, 3]
    # number=2: phi[2]=2. phi[2] becomes 1. multiple=4..3 empty.
    # number=3: phi[3]=3. phi[3] becomes 2. multiple=6..3 empty.
    # phi = [0, 1, 1, 2]
    # answer = 1.
    # number=1: 1/phi[1] = 1/1 = 1. (1 < 1 is False) answer remains 1.
    # number=2: 2/phi[2] = 2/1 = 2. (1 < 2 is True) answer becomes 2.
    # number=3: 3/phi[3] = 3/2 = 1.5. (2/1 = 2. 2 < 1.5 is False) answer remains 2.
    assert solution(3) == 2

def test_solution_boundary_case_n_4():
    """Tests the solution for n=4."""
    # n=4. phi = [0, 1, 2

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_input_validation_zero():
    """
    Test case to ensure solution raises ValueError when n is zero, as per the implementation.
    """
    with pytest.raises(ValueError, match="Please enter an integer greater than 0"):
        solution(0)

def test_solution_input_validation_negative():
    """
    Test case to ensure solution raises ValueError when n is negative.
    """
    with pytest.raises(ValueError, match="Please enter an integer greater than 0"):
        solution(-5)

def test_solution_known_value_n_10():
    """
    Test case to verify the known result for n=10, which is 6, based on doctest.
    """
    assert solution(10) == 6

def test_solution_known_value_n_100():
    """
    Test case to verify the known result for n=100, which is 30, based on doctest.
    """
    assert solution(100) == 30

def test_solution_known_value_n_9973():
    """
    Test case to verify the known result for n=9973, which is 2310, based on doctest.
    """
    assert solution(9973) == 2310

def test_solution_edge_case_n_one():
    """
    Test case for the boundary condition n=1.
    phi[1] is initialized to 1.
    k=1: 1/phi[1] = 1/1 = 1.
    k=2: phi[2] becomes 1. 2/phi[2] = 2/1 = 2.
    The maximum should be 2 (at k=2).
    """
    # Tracing: n=1. phi initialized as [0, 1]. Loop for phi calculation runs from 2 to 1 (does not run).
    # answer starts at 1.
    # number=1: 1/phi[1] = 1/1 = 1. answer becomes 1.
    # number=2: phi[2] is 2 initially. phi[2] == 2 is True. phi[2] becomes 1.
    # For multiple=4, 6... (out of bounds).
    # 2/phi[2] = 2/1 = 2. Since 1 < 2, answer becomes 2.
    assert solution(1) == 2

def test_solution_boundary_case_n_4():
    """
    Test case to verify the result for n=4.
    phi calculation trace:
    Initial phi = [0, 1, 2, 3, 4]
    number=2: phi[2]=2. phi[2] becomes 1. multiples: 4. phi[4] = (4//2)*(2-1) = 2*1 = 2.
    number=3: phi[3]=3. phi[3] becomes 2. multiples: 6 (out of bounds).
    Final phi (up to 4): [0, 1, 1, 2, 2]
    k=1: 1/phi[1] = 1/1 = 1. answer=1.
    k=2: 2/phi[2] = 2/1 = 2. answer=2.
    k=3: 3/phi[3] = 3/2 = 1.5. 2/1=2 > 1.5. answer=2.
    k=4: 4/phi[4] = 4/2 = 2. 2/2=1. 2 is not < 1. (If strict inequality is used, answer remains 2).
    If answer/phi[answer] < number/phi[number]:
    k=4: 2/2 < 4/2 => 1 < 2. answer becomes 4.
    Expected result: 4.
    """
    assert solution(4) == 4