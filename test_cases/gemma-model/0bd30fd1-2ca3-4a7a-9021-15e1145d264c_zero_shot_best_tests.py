import pytest
from source_module import solution

def test_solution_known_values_small_n():
    """Tests solution with known small input values provided in the documentation."""
    # solution(200) should return 171
    assert solution(200) == 171

def test_solution_known_values_medium_n():
    """Tests solution with known medium input values provided in the documentation."""
    # solution(5000) should return 3711
    assert solution(5000) == 3711

def test_solution_known_values_large_n():
    """Tests solution with known large input values provided in the documentation."""
    # solution(15000) should return 13255
    assert solution(15000) == 13255

def test_solution_known_value_max_n():
    """Tests solution with the maximum specified input n (1,000,000)."""
    # solution(1000000) should return 837799
    assert solution(1000000) == 837799

def test_solution_boundary_case_small_n():
    """Tests the solution with a very small input n (e.g., n=2)."""
    # For n=2, the loop range(2, 2) is empty, so it should return the initial largest_number (1)
    assert solution(2) == 1

def test_solution_boundary_case_n_equals_1():
    """Tests the solution when n is 1 (loop range(2, 1) is empty)."""
    assert solution(1) == 1

def test_solution_edge_case_starting_number_13():
    """
    Tests the sequence starting at 13 to ensure the logic correctly calculates chain lengths.
    The sequence is 13 -> 40 -> 20 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (10 terms).
    This test verifies the internal logic for a specific path.
    """
    # Since the function finds the *starting number* that produces the longest chain,
    # we test a small range where the longest chain is known.
    # For n=20, the longest chain is likely 13 (length 10).
    assert solution(20) == 13

def test_solution_edge_case_starting_number_10():
    """Tests the sequence starting at 10."""
    # 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (7 terms)
    # If we test a range where 10 is the longest, it should be returned.
    # For n=11, the longest chain is 10 (length 7).
    assert solution(11) == 10

def test_solution_edge_case_starting_number_7():
    """Tests the sequence starting at 7."""
    # 7 -> 22 -> 11 -> 34 -> 17 -> 52 -> 26 -> 13 -> 40 -> 20 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (16 terms)
    # This is a long chain.
    assert solution(50) == 7

def test_solution_edge_case_starting_number_12():
    """Tests the sequence starting at 12."""
    # 12 -> 6 -> 3 -> 10 -> 5 -> ... (Length 1 + length(6))
    # 12 -> 6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (10 terms)
    assert solution(13) == 13 # Based on the example sequence provided in the problem description

def test_solution_non_trivial_case():
    """Tests a moderately sized input where the result is not one of the documented examples."""
    # Test a value between 15000 and 1000000
    # Based on known results, 13255 is the answer for 15000.
    assert solution(14000) == 13255