from unittest.mock import call
import pytest
from source_module import backtrack, generate_parenthesis

def test_backtrack_n_equals_2_matches_doctest():
    """
    Tests the backtrack function with n=2, verifying it produces the expected result
    as described in the docstring example.
    """
    result: list[str] = []
    backtrack("", 0, 0, 2, result)
    expected = ['(())', '()()']
    assert result == expected

def test_backtrack_n_equals_1():
    """
    Tests the backtrack function with n=1.
    """
    result: list[str] = []
    backtrack("", 0, 0, 1, result)
    expected = ['()']
    assert result == expected

def test_generate_parenthesis_n_equals_1_matches_doctest():
    """
    Tests generate_parenthesis for n=1, verifying it matches the doctest.
    """
    n = 1
    expected = ['()']
    result = generate_parenthesis(n)
    assert result == expected

def test_generate_parenthesis_n_equals_2_matches_doctest():
    """
    Tests generate_parenthesis for n=2, verifying it matches the doctest.
    """
    n = 2
    expected = ['(())', '()()']
    result = generate_parenthesis(n)
    assert result == expected

def test_generate_parenthesis_n_equals_3_matches_doctest():
    """
    Tests generate_parenthesis for n=3, verifying it matches the doctest.
    """
    n = 3
    expected = ['((()))', '(()())', '(())()', '()(())', '()()()']
    result = generate_parenthesis(n)
    assert result == expected

def test_generate_parenthesis_n_equals_0():
    """
    Tests generate_parenthesis for n=0. Should return a list containing an empty string
    if the logic handles n=0 gracefully (0 pairs means 0 length string).
    Based on the logic, backtrack("", 0, 0, 0, result) will immediately append ""
    if len(partial) == 2*0 (0).
    """
    n = 0
    # When n=0, backtrack("", 0, 0, 0, result) runs. len("") == 2*0 is True. result.append("")
    expected = [""]
    result = generate_parenthesis(n)
    assert result == expected

def test_backtrack_recursion_path_open_first():
    """
    Tests a specific recursive path in backtrack where the open parenthesis is added first.
    This checks the first branch of the conditional logic.
    """
    result: list[str] = []
    # Start with n=2. The first call should prioritize adding '('.
    backtrack("", 0, 0, 2, result)
    # We don't assert the full result here, just ensure it runs without error and produces *some* valid result.
    # For n=2, the result should be ['(())', '()()']
    assert len(result) > 0

def test_backtrack_recursion_path_close_second():
    """
    Tests a specific recursive path in backtrack where the close parenthesis is added second,
    which is only allowed if close_count < open_count.
    """
    result: list[str] = []
    # Start with n=2. If the first step is to add ')' (which is invalid initially, but tests the condition),
    # it should be blocked by close_count < open_count (0 < 0 is False).
    # We test a state where adding ')' IS allowed, e.g., after adding '('.
    
    # Simulate the state after adding one open parenthesis: partial='(', open_count=1, close_count=0
    backtrack("(", 1, 0, 2, result)
    # Now, close_count (0) < open_count (1) is True, so it should branch to adding ')'.
    # The next call will be backtrack("()", 1, 1, 2, result)
    assert len(result) > 0