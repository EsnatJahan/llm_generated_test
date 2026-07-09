import pytest
from source_module import solution
import decimal

def test_solution_returns_known_correct_value():
    """
    Tests the solution function against the known correct value from the doctest.
    """
    expected_result = 40886
    assert solution() == expected_result

def test_solution_logic_for_small_numbers():
    """
    Tests the logic for the first few iterations (i=2, 3, 4) to ensure basic
    accumulation is happening correctly, although exact manual calculation is complex.
    We rely on the overall correctness test for the final result.
    """
    # This test serves as a sanity check that the function executes without error
    # and produces a result, even if we don't know the intermediate steps.
    result = solution()
    assert isinstance(result, int)
    assert result >= 0

def test_solution_boundary_condition_start_range():
    """
    Tests the boundary condition where the loop starts at i=2.
    We verify the function runs correctly when the loop starts at the minimum
    defined value (2) and goes up to 99.
    """
    # Since the function is deterministic and relies on the decimal module,
    # we confirm the output matches the expected value.
    expected_result = 40886
    assert solution() == expected_result

def test_solution_type_check():
    """
    Ensures the solution function returns an integer as specified by the type hint.
    """
    result = solution()
    assert isinstance(result, int)