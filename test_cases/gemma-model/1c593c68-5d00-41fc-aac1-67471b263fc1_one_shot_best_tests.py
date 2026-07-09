import pytest
from source_module import solution

def test_solution_known_values_small():
    """Tests the solution function against known values provided in the docstrings."""
    assert solution(3) == 0
    assert solution(10) == 3
    assert solution(100) == 25
    assert solution(110) == 27

def test_solution_boundary_condition_n_limit_small():
    """Tests the solution function with a small n_limit where the result should be 0."""
    # Since the logic involves n_sol array of size n_limit, testing a small limit
    # ensures the array indexing and loop bounds are handled correctly for small inputs.
    assert solution(1) == 0
    assert solution(2) == 0

def test_solution_boundary_condition_n_limit_large():
    """Tests the solution function with a larger n_limit to ensure performance and correctness."""
    # Test a limit slightly larger than the known values to ensure the counting mechanism works.
    # We expect the result to be non-decreasing with n_limit.
    assert solution(1000) >= 25

def test_solution_n_limit_where_no_solutions_exist():
    """Tests a limit where it is expected that no n values will have exactly one solution."""
    # Based on the problem context, we expect the count to be 0 for very small limits.
    assert solution(1) == 0

def test_solution_n_limit_where_solutions_exist():
    """Tests a limit where solutions are expected to be found."""
    # Test a limit where we expect solutions to be found, e.g., slightly above 10.
    assert solution(11) >= 3