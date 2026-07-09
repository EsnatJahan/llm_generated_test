import pytest
from source_module import solution

def test_solution_example_min_total_2():
    """Tests the solution with min_total = 2, expecting the documented result 3."""
    assert solution(2) == 3

def test_solution_example_min_total_4():
    """Tests the solution with min_total = 4, expecting the documented result 15."""
    assert solution(4) == 15

def test_solution_example_min_total_21():
    """Tests the solution with min_total = 21, expecting the documented result 85."""
    assert solution(21) == 85

def test_solution_boundary_condition_just_below_known_value():
    """Tests a value just below the threshold where the result should be the previous known value."""
    # Based on the sequence derived from the problem, if solution(21) is 85,
    # we expect solution(20) to be less than 85.
    # We test a value slightly less than 21.
    # Since the logic is complex, we rely on the documented behavior for known inputs.
    # We test a value that should yield a result smaller than 85.
    assert solution(20) < 85

def test_solution_large_input_10_to_12():
    """Tests the solution with a large input value near the problem's target 10^12."""
    # We test a value slightly less than 10^12 to ensure the logic scales.
    # Since the exact result for 10^12 is not provided, we test a value close to it.
    min_total_large = 10**12 - 1
    # We expect the result to be slightly less than the result for 10^12
    result = solution(min_total_large)
    # We assert that the result is positive and reasonable, though we cannot assert the exact value without running the full sequence logic.
    assert result > 0

def test_solution_minimum_input():
    """Tests the solution with the smallest possible positive integer input (min_total=1)."""
    # Based on the logic, solution(1) should yield a small result.
    # Tracing the loop for min_total=1:
    # Initial: prev_numerator=1, prev_denominator=0, numerator=1, denominator=1
    # Loop condition: numerator <= 2*1 - 1 (1 <= 1) -> True
    # 1. prev_numerator = 1 + 2*1 = 3
    #    numerator = 1 + 2*3 = 7
    #    prev_denominator = 0 + 2*1 = 2
    #    denominator = 1 + 2*2 = 5
    # Loop condition: numerator <= 2*1 - 1 (7 <= 1) -> False. Loop terminates.
    # Return: (5 + 1) // 2 = 3
    assert solution(1) == 3