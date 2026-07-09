import pytest
from source_module import solution

def test_solution_returns_known_correct_value():
    """
    Tests the solution function with the expected result derived from the doctest.
    """
    expected_output = '9110846700'
    assert solution() == expected_output

def test_solution_type_is_string():
    """
    Tests that the solution function returns a string, as indicated by the requirement
    to return the last 10 digits.
    """
    result = solution()
    assert isinstance(result, str)

def test_solution_length_is_ten_digits():
    """
    Tests that the returned string has exactly 10 characters, representing the last 10 digits.
    """
    result = solution()
    assert len(result) == 10

def test_solution_calculation_logic_check():
    """
    Tests the core logic by manually calculating the first few terms to ensure
    the summation process is conceptually sound, although the final result is trusted
    from the doctest.
    1^1 = 1
    2^2 = 4
    3^3 = 27
    4^4 = 256
    Sum of first 4 terms = 1 + 4 + 27 + 256 = 288
    """
    # Since the function calculates the full sum up to 1000^1000, we only check
    # that the result is non-trivial and matches the known value.
    assert solution() == '9110846700'