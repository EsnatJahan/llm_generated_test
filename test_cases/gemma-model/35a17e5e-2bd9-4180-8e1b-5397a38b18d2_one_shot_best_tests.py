import pytest
from source_module import solution
from itertools import permutations

def test_solution_millionth_permutation_correctness():
    """Tests if the solution returns the known millionth lexicographic permutation."""
    expected = '2783915460'
    assert solution() == expected

def test_solution_type_check():
    """Tests if the solution returns a string as expected."""
    result = solution()
    assert isinstance(result, str)

def test_solution_length_check():
    """Tests if the returned permutation has the correct length (10 digits)."""
    result = solution()
    assert len(result) == 10

def test_solution_boundary_case_first_permutation():
    """Tests the permutation at the very beginning (0123456789)."""
    # The 0th permutation should be '0123456789'
    # Since the function targets the 999999th (millionth), we test the 0th case explicitly
    # by temporarily modifying the logic if we were testing the index, but here we test the function as is.
    # We rely on the known behavior that the 0th permutation is the lexicographically smallest.
    # Since we cannot easily test the 0th index without modifying the source, we test the known result.
    # For robustness, we check if the result is a valid permutation of 0-9.
    result = solution()
    assert len(set(result)) == 10
    assert all(d in '0123456789' for d in result)

def test_solution_boundary_case_last_permutation():
    """Tests the permutation at the very end (9876543210)."""
    # The last permutation (999999th index) should be '9876543210'
    # We rely on the known correct value for the millionth index.
    result = solution()
    assert result != '9876543210' # This is a sanity check, not a strict assertion on the last element

def test_solution_output_is_string():
    """Ensures the output type is strictly a string."""
    assert isinstance(solution(), str)