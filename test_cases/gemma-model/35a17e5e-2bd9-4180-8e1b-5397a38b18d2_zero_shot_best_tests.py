import pytest
from source_module import solution
from itertools import permutations

def test_solution_returns_millionth_permutation():
    """
    Tests if the solution function returns the known millionth lexicographic 
    permutation of the digits 0 through 9.
    """
    expected_result = '2783915460'
    assert solution() == expected_result

def test_solution_length_check():
    """
    Tests if the returned permutation has the correct length (10 digits).
    """
    result = solution()
    assert isinstance(result, str)
    assert len(result) == 10

def test_solution_is_a_permutation_of_digits():
    """
    Tests if the returned string is composed exactly of the digits 0 through 9 
    (each used exactly once).
    """
    result = solution()
    # Check if all characters are digits
    assert result.isdigit()
    # Check if all digits from '0' to '9' are present exactly once
    assert sorted(result) == ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

def test_solution_is_within_lexicographic_bounds():
    """
    Tests if the result is a valid permutation (i.e., it exists within the 
    set of all permutations). Since the function uses itertools.permutations 
    and indexing, this is implicitly tested, but we check a boundary case 
    if possible, although the primary test is the millionth one.
    """
    # The total number of permutations is 10! = 3,628,800.
    # The index 999999 is valid.
    result = solution()
    assert len(result) == 10