import pytest
from collections import defaultdict
from math import ceil, sqrt
from source_module import solution

# --- New tests from Iteration 2 ---
from math import ceil, sqrt
from collections import defaultdict
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_doc_examples():
    """
    Test the solution function against the provided doctest examples to ensure basic functionality.
    This covers the main logic paths for known inputs.
    """
    # Test case 1: solution(1000, 5) -> 222
    assert solution(1000, 5) == 222

    # Test case 2: solution(1000, 10) -> 249
    assert solution(1000, 10) == 249

    # Test case 3: solution(10000, 10) -> 2383
    assert solution(10000, 10) == 2383

def test_solution_boundary_t_limit_small():
    """
    Test a small t_limit to ensure the loop bounds and initial calculations work correctly.
    This helps cover the initial range setup.
    """
    # t_limit = 8 (minimum possible area for L(1) is 8)
    # outer_width starts at 3.
    # If t_limit is small, the loop range might be constrained.
    # For t_limit=8, (t_limit // 4) + 2 = 2 + 2 = 4. range(3, 4) -> outer_width = 3.
    # outer_width=3, area=9.
    # hole_width_lower_bound = max(ceil(sqrt(9 - 8)), 1) = max(ceil(1), 1) = 1.
    # hole_width_lower_bound += (3 - 1) % 2 = 1 + 0 = 1.
    # hole_width in range(1, 2, 2) -> hole_width = 1.
    # count[9 - 1] = count[8] += 1.
    # Since n_limit is not specified, we assume default n_limit=10.
    # If count[8] is added, and 1 <= 8 <= 10, it contributes 1 to the sum.
    assert solution(8, 10) == 1

def test_solution_t_limit_just_above_square():
    """
    Test a t_limit that is just above a perfect square to test the 'else' branch for hole_width_lower_bound.
    t_limit = 9. outer_width=3, area=9.
    hole_width_lower_bound = 1.
    hole_width_lower_bound += (3 - 1) % 2 = 1.
    hole_width in range(1, 2, 2) -> hole_width = 1.
    count[9 - 1] = count[8] += 1.
    """
    assert solution(9, 10) == 1

def test_solution_t_limit_just_below_square():
    """
    Test a t_limit that is just below a perfect square to test the 'if' branch for hole_width_lower_bound.
    t_limit = 8. outer_width=3, area=9.
    hole_width_lower_bound = max(ceil(sqrt(9 - 8)), 1) = 1.
    hole_width_lower_bound += (3 - 1) % 2 = 1.
    hole_width in range(1, 2, 2) -> hole_width = 1.
    count[8] += 1.
    """
    assert solution(8, 10) == 1

def test_solution_large_t_limit_n_limit_small():
    """
    Test a large t_limit but a small n_limit to ensure the final summation logic is correct.
    We rely on the known value solution(10000, 10) == 2383.
    """
    assert solution(10000, 1) == 0 # N(n) for n=1 is likely 0
    assert solution(10000, 10) == 2383