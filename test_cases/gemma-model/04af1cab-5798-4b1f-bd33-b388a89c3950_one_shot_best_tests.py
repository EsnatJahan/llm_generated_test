import pytest
import numpy as np
from unittest.mock import patch
from source_module import solve_linear_system

def test_solve_linear_system_example_case():
    """
    Test the provided doctest example to ensure the function correctly solves the system
    with partial pivoting.
    """
    # FIX: Replicating the exact example from the docstring to confirm correctness.
    A = np.array([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], dtype=float)
    B = np.array([8, -11, -3], dtype=float)
    matrix = np.column_stack((A, B))
    expected_solution = np.array([2., 3., -1.])
    
    solution = solve_linear_system(matrix)
    assert np.allclose(solution, expected_solution)

def test_solve_linear_system_singular_zero_matrix():
    """
    Test the case where the input matrix is all zeros, which should result in a singular matrix error.
    """
    # FIX: This test checks the documented behavior for a singular matrix.
    matrix = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], dtype=float)
    with pytest.raises(ValueError, match="Matrix is singular"):
        solve_linear_system(matrix)

def test_solve_linear_system_non_square_matrix():
    """
    Test the case where the number of rows does not equal the number of columns (excluding the constant column).
    """
    # FIX: Testing the documented behavior for non-square matrices.
    matrix = np.array([[1, 2, 3], [4, 5, 6]]) # 2 rows, 2 variables (2 columns in A part)
    with pytest.raises(ValueError, match="Matrix is not square"):
        solve_linear_system(matrix)

def test_solve_linear_system_identity_matrix():
    """
    Test a simple case: an identity matrix augmented with a solution vector.
    """
    # FIX: Testing a simple, well-conditioned case.
    A = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=float)
    B = np.array([5.0, 10.0], dtype=float)
    matrix = np.column_stack((A, B))
    expected_solution = np.array([5.0, 10.0])
    
    solution = solve_linear_system(matrix)
    assert np.allclose(solution, expected_solution)

def test_solve_linear_system_pivoting_required():
    """
    Test a case where pivoting is necessary to ensure stability and correctness.
    This tests the logic within the lead element search loop.
    """
    # FIX: Creating a matrix where the first element is zero, forcing a swap.
    # System:
    # 0x + 1y = 1
    # 1x + 0y = 2
    A = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=float)
    B = np.array([1.0, 2.0], dtype=float)
    matrix = np.column_stack((A, B))
    # Expected solution: x=2, y=1
    expected_solution = np.array([2.0, 1.0])
    
    solution = solve_linear_system(matrix)
    assert np.allclose(solution, expected_solution)

def test_solve_linear_system_small_system():
    """
    Test a very small 2x2 system to check the back-substitution logic.
    """
    # FIX: Testing a minimal, non-trivial system.
    A = np.array([[3.0, 1.0], [1.0, 2.0]], dtype=float)
    B = np.array([9.0, 8.0], dtype=float) # Solution: x=2, y=3 (3x+y=9, x+2y=8 -> 3(2)+3=9, 2+2(3)=8)
    matrix = np.column_stack((A, B))