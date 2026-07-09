import pytest
from source_module import binomial_coefficient, catalan_number, factorial, binary_tree_count

def test_binomial_coefficient_normal_case():
    """Tests binomial_coefficient with a standard case C(4, 2) = 6."""
    assert binomial_coefficient(4, 2) == 6

def test_binomial_coefficient_symmetry():
    """Tests binomial_coefficient using the symmetry property C(n, k) = C(n, n-k)."""
    # C(5, 3) should equal C(5, 2) = 10
    assert binomial_coefficient(5, 3) == 10

def test_binomial_coefficient_edge_case_k_is_zero():
    """Tests binomial_coefficient when k is 0, C(n, 0) should be 1."""
    assert binomial_coefficient(10, 0) == 1

def test_binomial_coefficient_edge_case_k_equals_n():
    """Tests binomial_coefficient when k equals n, C(n, n) should be 1."""
    assert binomial_coefficient(7, 7) == 1

def test_binomial_coefficient_edge_case_n_equals_k():
    """Tests binomial_coefficient when n equals k, C(n, n) should be 1."""
    assert binomial_coefficient(5, 5) == 1

def test_binomial_coefficient_larger_numbers():
    """Tests binomial_coefficient with slightly larger inputs."""
    # C(6, 3) = 20
    assert binomial_coefficient(6, 3) == 20

def test_catalan_number_known_values():
    """Tests catalan_number against known values from doctests."""
    assert catalan_number(5) == 42
    assert catalan_number(6) == 132

def test_catalan_number_small_cases():
    """Tests catalan_number for small node counts."""
    # C(0) = 1 (Implied, though not explicitly tested by doctest, C(n) = 1 for n=0)
    # Since the implementation uses binomial_coefficient(0, 0) // 1 = 1
    assert catalan_number(0) == 1
    # C(1) = 1
    assert catalan_number(1) == 1
    # C(2) = 2
    assert catalan_number(2) == 2
    # C(3) = 5
    assert catalan_number(3) == 5

def test_catalan_number_larger_case():
    """Tests catalan_number for a slightly larger input."""
    # C(7) = 429
    assert catalan_number(7) == 429

def test_factorial_positive_integers():
    """Tests factorial function for small positive integers."""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(3) == 6
    assert factorial(5) == 120

def test_factorial_larger_positive_integer():
    """Tests factorial function for a moderately larger positive integer."""
    # 10! = 3628800
    assert factorial(10) == 3628800

def test_factorial_negative_input_raises_value_error():
    """Tests that factorial raises ValueError for negative inputs as per doctest."""
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-1)

def test_binary_tree_count_known_values():
    """Tests binary_tree_count against known values from doctests."""
    assert binary_tree_count(5) == 5040
    assert binary_tree_count(6) == 95040

def test_binary_tree_count_zero_nodes():
    """Tests binary_tree_count for 0 nodes (Catalan(0) * Factorial(0) = 1 * 1 = 1)."""
    # catalan_number(0) = 1, factorial(0) = 1. Result should be 1.
    assert binary_tree_count(0) == 1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binomial_coefficient, catalan_number, factorial, binary_tree_count

def test_binomial_coefficient_large_n_k() -> None:
    """
    FIX: Added a test case for larger numbers to ensure robustness beyond small examples.
    Test case: C(10, 3) = 10*9*8 / (3*2*1) = 120
    """
    assert binomial_coefficient(10, 3) == 120

def test_binomial_coefficient_edge_case_n_equals_k() -> None:
    """
    FIX: Explicitly test the case where n equals k (C(n, n) should be 1).
    """
    assert binomial_coefficient(5, 5) == 1

def test_binomial_coefficient_edge_case_k_is_zero() -> None:
    """
    FIX: Explicitly test the case where k is 0 (C(n, 0) should be 1).
    """
    assert binomial_coefficient(10, 0) == 1

def test_catalan_number_zero_nodes() -> None:
    """
    FIX: Test the edge case for node_count = 0.
    Based on the formula: C(0) = binomial_coefficient(0, 0) // (0 + 1) = 1 // 1 = 1.
    """
    assert catalan_number(0) == 1

def test_catalan_number_small_cas() -> None:
    """
    FIX: Re-verifying known small values from doctests for completeness.
    """
    assert catalan_number(1) == 1  # C(2, 1) / 2 = 2 / 2 = 1
    assert catalan_number(2) == 2  # C(4, 2) / 3 = 6 / 3 = 2
    assert catalan_number(3) == 5  # C(6, 3) / 4 = 20 / 4 = 5
    assert catalan_number(4) == 14 # C(8, 4) / 5 = 70 / 5 = 14

def test_catalan_number_known_values() -> None:
    """
    FIX: Verifying the known values provided in the problem description's context.
    """
    assert catalan_number(5) == 42
    assert catalan_number(6) == 132

def test_factorial_positive_numbers() -> None:
    """
    FIX: Test factorial for small positive integers.
    """
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120

def test_factorial_negative_input_raises_value_error() -> None:
    """
    FIX: Test the documented behavior for negative input to factorial, which should raise ValueError.
    """
    with pytest.raises(ValueError, match="factorial() not defined for negative values"):
        factorial(-1)

@patch('source_module.catalan_number')
def test_binary_tree_count_mocked_catalan(mock_catalan):
    """
    FIX: Test binary_tree_count by mocking catalan_number to isolate the multiplication logic.
    We test if binary_tree_count correctly multiplies the result of catalan_number(n) by factorial(n).
    """
    # Setup mock: If node_count is 5, we expect catalan_number(5) * factorial(5) = 5040
    mock_catalan.return_value = 42  # Expected result for n=5
    
    # Expected calculation: catalan_number(5) * factorial(5) = 42 * 120 = 5040
    expected_result = 5040
    
    assert binary_tree_count(5) == expected_result
    mock_catalan.assert_called_once_with(5)