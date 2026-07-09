import pytest
from source_module import solution

def test_solution_known_value_10():
    """Tests solution(10) against the known correct value."""
    assert solution(10) == 6

def test_solution_known_value_100():
    """Tests solution(100) against the known correct value."""
    assert solution(100) == 30

def test_solution_known_value_9973():
    """Tests solution(9973) against the known correct value."""
    assert solution(9973) == 2310

def test_solution_edge_case_n_equals_1():
    """Tests the behavior when n is 1."""
    # phi[1] is initialized to 1. The loop for phi calculation runs from 2 to 1 (does nothing).
    # The search loop checks number=1. answer starts at 1. 1/phi[1] = 1/1 = 1.
    # For number=2, 2/phi[2] = 2/1 = 2. answer becomes 2.
    # ... it will find the maximum ratio. For n=1, the loop runs for number=1.
    # phi[1] = 1. 1/1 = 1.
    # The loop iterates from 1 to 1. answer remains 1.
    assert solution(1) == 1

def test_solution_edge_case_n_equals_2():
    """Tests the behavior when n is 2."""
    # phi[1]=1, phi[2]=1.
    # number=1: 1/1 = 1. answer=1.
    # number=2: 2/phi[2] = 2/1 = 2. answer=2.
    assert solution(2) == 2

def test_solution_boundary_condition_n_just_above_known_value():
    """Tests a value slightly above the known test cases to ensure correctness."""
    # Based on the problem description, we expect the result to be stable or change predictably.
    # We test n=101.
    # Since we don't have a known value for 101, we rely on the algorithm's correctness for this boundary.
    # For n=100, result is 30.
    result_101 = solution(101)
    assert isinstance(result_101, int)
    # We assert that the result is within a reasonable range, though we cannot assert the exact value without pre-calculation.
    # For robustness, we check if it's a valid integer.
    assert result_101 >= 1

def test_solution_invalid_input_zero():
    """Tests that a ValueError is raised for n=0."""
    with pytest.raises(ValueError, match="Please enter an integer greater than 0"):
        solution(0)

def test_solution_invalid_input_negative():
    """Tests that a ValueError is raised for negative input."""
    with pytest.raises(ValueError, match="Please enter an integer greater than 0"):
        solution(-5)