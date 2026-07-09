import pytest
import numpy as np
from source_module import solve_linear_system

def test_solve_linear_system_normal_case():
    """
    Tests the function with a standard, solvable linear system based on the doctest example.
    """
    A = np.array([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], dtype=float)
    B = np.array([8, -11, -3], dtype=float)
    matrix = np.column_stack((A, B))
    expected_solution = np.array([2., 3., -1.])
    
    solution = solve_linear_system(matrix)
    
    assert np.allclose(solution, expected_solution)

def test_solve_linear_system_singular_matrix():
    """
    Tests that solve_linear_system raises a ValueError for a singular matrix.
    """
    # Example of a singular matrix (rows are linearly dependent)
    singular_matrix = np.array([[1, 2, 3], [2, 4, 6], [0, 1, 1]], dtype=float)
    
    with pytest.raises(ValueError, match="Matrix is singular"):
        solve_linear_system(singular_matrix)

def test_solve_linear_system_non_square_matrix_too_few_columns():
    """
    Tests that solve_linear_system raises a ValueError if the matrix is not square (rows != columns).
    """
    # 3 rows, 2 columns (num_of_columns = 1, num_of_rows = 3)
    non_square_matrix = np.array([[1, 2], [3, 4], [5, 6]], dtype=float)
    
    with pytest.raises(ValueError, match="Matrix is not square"):
        solve_linear_system(non_square_matrix)

def test_solve_linear_system_non_square_matrix_too_many_columns():
    """
    Tests that solve_linear_system raises a ValueError if the matrix is not square (rows != columns).
    """
    # 2 rows, 3 columns (num_of_columns = 2, num_of_rows = 2) -> This is square (2x2)
    # Let's test a 2x3 matrix
    non_square_matrix = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)
    
    with pytest.raises(ValueError, match="Matrix is not square"):
        solve_linear_system(non_square_matrix)

def test_solve_linear_system_zero_matrix_singular():
    """
    Tests the specific case of a zero matrix, which should be singular.
    """
    zero_matrix = np.array([[0, 0, 0], [0, 0, 0]], dtype=float)
    
    with pytest.raises(ValueError, match="Matrix is singular"):
        solve_linear_system(zero_matrix)

def test_solve_linear_system_single_equation_singular():
    """
    Tests a 1x1 matrix that is singular (zero on the diagonal).
    """
    singular_matrix = np.array([[0, 5]], dtype=float)
    
    # num_of_rows = 1, num_of_columns = 1. It is square.
    # The pivot check `abs(ab[column_num, column_num]) < 1e-8` should catch this.
    with pytest.raises(ValueError, match="Matrix is singular"):
        solve_linear_system(singular_matrix)

def test_solve_linear_system_identity_matrix():
    """
    Tests a simple identity matrix system to ensure correct solution (x = [1, 1, ...]).
    """
    A = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]], dtype=float)
    B = np.array([1, 2, 3], dtype=float)
    matrix = np.column_stack((A, B))
    expected_solution = np.array([1., 2., 3.])
    
    solution = solve_linear_system(matrix)
    
    assert np.allclose(solution, expected_solution)

# --- New tests from Iteration 2 ---
import pytest
import numpy as np
from unittest.mock import patch
from source_module import solve_linear_system

def test_example_from_docstring():
    """
    Test the primary example provided in the docstring to ensure correct solution calculation.
    This verifies the core functionality described in the documentation.
    """
    # FIX: This test verifies the known correct values from the docstring.
    A = np.array([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], dtype=float)
    B = np.array([8, -11, -3], dtype=float)
    matrix = np.column_stack((A, B))
    expected_solution = np.array([2., 3., -1.])
    
    solution = solve_linear_system(matrix)
    assert np.allclose(solution, expected_solution)

def test_singular_matrix_raises_value_error():
    """
    Test case derived from doctest: A matrix that is singular (all zeros) should raise ValueError.
    This specifically targets the singular matrix check.
    """
    # FIX: This test addresses the failure case where a singular matrix is passed.
    singular_matrix = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], dtype=float)
    with pytest.raises(ValueError, match="Matrix is singular"):
        solve_linear_system(singular_matrix)

def test_non_square_matrix_too_few_columns_raises_value_error():
    """
    Test case derived from doctest: A matrix with more rows than columns should raise ValueError.
    This checks the initial squareness check.
    """
    # FIX: This test addresses the failure case where the matrix is not square (M > N).
    non_square_matrix = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]], dtype=float)
    with pytest.raises(ValueError, match="Matrix is not square"):
        solve_linear_system(non_square_matrix)

def test_non_square_matrix_too_many_columns_raises_value_error():
    """
    Test case derived from doctest: A matrix with fewer columns than rows should raise ValueError.
    This checks the initial squareness check (M < N).
    """
    # FIX: This test addresses the failure case where the matrix is not square (M < N).
    non_square_matrix = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]], dtype=float)
    with pytest.raises(ValueError, match="Matrix is not square"):
        solve_linear_system(non_square_matrix)

def test_single_equation_singular_matrix_raises_value_error():
    """
    Test case derived from doctest: A 1x3 matrix (1 row, 2 columns for coefficients) should fail the square check.
    This ensures the initial check handles minimal non-square cases correctly.
    """
    # FIX: This test ensures the initial check handles a minimal non-square case correctly.
    single_row_matrix = np.array([[1.0, 2.0, 3.0]], dtype=float)
    with pytest.raises(ValueError, match="Matrix is not square"):
        solve_linear_system(single_row_matrix)

def test_identity_matrix():
    """
    Test case for an identity matrix to ensure the back-substitution and pivoting work correctly
    for a simple, well-conditioned system.
    """
    # FIX: This test ensures the logic holds for a simple, well-conditioned matrix.
    # If A=I, then B=x, so solution should be B.
    A = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=float)
    B = np.array([5.0, -2.0], dtype=float)
    matrix = np.column_stack((A, B))
    expected_solution = np.array([5.0, -2.0])
    
    solution = solve_linear_system(matrix)
    assert np.allclose(solution, expected_solution)