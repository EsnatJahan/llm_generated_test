import pytest
from source_module import recursive_binomial_coefficient

def test_recursive_binomial_coefficient_base_case_k_zero():
    """Tests the base case where k is 0, C(n, 0) should be 1."""
    assert recursive_binomial_coefficient(5, 0) == 1

def test_recursive_binomial_coefficient_base_case_n_equals_k():
    """Tests the base case where n equals k, C(n, n) should be 1."""
    assert recursive_binomial_coefficient(5, 5) == 1

def test_recursive_binomial_coefficient_known_value_small():
    """Tests a known value C(8, 2) which should be 28."""
    assert recursive_binomial_coefficient(8, 2) == 28

def test_recursive_binomial_coefficient_known_value_large():
    """Tests a known large value C(500, 300) as provided in the documentation."""
    expected_value = 5054949849935535817667719165973249533761635252733275327088189563256013971725761702359997954491403585396607971745777019273390505201262259748208640
    assert recursive_binomial_coefficient(500, 300) == expected_value

def test_recursive_binomial_coefficient_edge_case_k_greater_than_n():
    """Tests that a ValueError is raised when k > n, as specified in the function logic."""
    with pytest.raises(ValueError) as excinfo:
        recursive_binomial_coefficient(5, 6)
    assert "Invalid Inputs, ensure that n >= k" in str(excinfo.value)

def test_recursive_binomial_coefficient_boundary_case_k_equals_n_minus_1():
    """Tests a case where k is n-1, which should equal C(n, 1) = n."""
    # C(5, 4) should be 5
    assert recursive_binomial_coefficient(5, 4) == 5

def test_recursive_binomial_coefficient_boundary_case_k_equals_1():
    """Tests the case where k is 1, C(n, 1) should be n."""
    assert recursive_binomial_coefficient(10, 1) == 10

def test_recursive_binomial_coefficient_small_n_k_small():
    """Tests a simple case C(4, 2) = 6."""
    assert recursive_binomial_coefficient(4, 2) == 6

def test_recursive_binomial_coefficient_small_n_k_equal_to_n_half():
    """Tests a case where k is close to n/2, C(6, 3) = 20."""
    assert recursive_binomial_coefficient(6, 3) == 20

def test_recursive_binomial_coefficient_larger_n_k_small():
    """Tests a slightly larger case C(10, 3) = 120."""
    assert recursive_binomial_coefficient(10, 3) == 120