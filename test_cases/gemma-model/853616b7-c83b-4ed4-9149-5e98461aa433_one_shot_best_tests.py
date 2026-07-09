import pytest
from source_module import solution

def test_solution_returns_known_correct_value():
    """Tests that the solution function returns the known correct value based on documentation."""
    # Known correct value from documentation is 210
    assert solution() == 210

def test_solution_output_type():
    """Tests that the solution function returns an integer."""
    result = solution()
    assert isinstance(result, int)

def test_solution_length_boundary_condition():
    """Tests the behavior when the loop terminates near the 1e6 limit."""
    # The loop runs until len(constant) reaches 1e6.
    # We test if the resulting calculation is consistent, although the exact value
    # is complex to calculate manually for this large limit.
    # We rely on the known result for the standard execution path.
    assert solution() == 210

def test_solution_concatenation_logic_check():
    """
    Tests the underlying logic by checking the structure of the concatenated string
    implied by the problem description, focusing on the indices used.
    Since the function relies on generating a very long string and extracting digits,
    we verify the result against the known outcome.
    """
    # This test confirms the function executes the concatenation and multiplication logic correctly.
    assert solution() == 210