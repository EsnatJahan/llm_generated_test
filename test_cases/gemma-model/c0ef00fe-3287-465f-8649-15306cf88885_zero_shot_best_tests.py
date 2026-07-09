import pytest
from source_module import recursive_binomial_coefficient

def test_binomial_coefficient_base_case_k_is_zero():
    """Tests the base case where k=0, C(n, 0) should be 1."""
    assert recursive_binomial_coefficient(5, 0) == 1

def test_binomial_coefficient_base_case_n_equals_k():
    """Tests the base case where n=k, C(n, n) should be 1."""
    assert recursive_binomial_coefficient(5, 5) == 1
    assert recursive_binomial_coefficient(0, 0) == 1

def test_binomial_coefficient_small_values():
    """Tests small, known binomial coefficients."""
    # C(4, 0) = 1
    assert recursive_binomial_coefficient(4, 0) == 1
    # C(4, 4) = 1
    assert recursive_binomial_coefficient(4, 4) == 1
    # C(4, 1) = 4
    assert recursive_binomial_coefficient(4, 1) == 4
    # C(4, 2) = 6
    assert recursive_binomial_coefficient(4, 2) == 6
    # C(6, 3) = 20
    assert recursive_binomial_coefficient(6, 3) == 20

def test_binomial_coefficient_known_value_8_2():
    """Tests the specific case C(8, 2) which is known to be 28."""
    assert recursive_binomial_coefficient(8, 2) == 28

def test_binomial_coefficient_edge_case_k_equals_n_minus_1():
    """Tests the case where k is n-1, C(n, n-1) should equal n."""
    # C(5, 4) = 5
    assert recursive_binomial_coefficient(5, 4) == 5
    # C(10, 9) = 10
    assert recursive_binomial_coefficient(10, 9) == 10

def test_binomial_coefficient_invalid_input_k_greater_than_n():
    """Tests that a ValueError is raised when k > n."""
    with pytest.raises(ValueError) as excinfo:
        recursive_binomial_coefficient(5, 6)
    assert "Invalid Inputs, ensure that n >= k" in str(excinfo.value)

def test_binomial_coefficient_larger_value_check():
    """Tests a moderately larger value to ensure recursive logic holds."""
    # C(10, 3) = (10/3) * C(9, 2) = (10/3) * (9/2) * C(8, 1) = (10/3) * (9/2) * (8/1) * C(7, 0)
    # C(10, 3) = (10*9*8)/(3*2*1) = 120
    assert recursive_binomial_coefficient(10, 3) == 120

def test_binomial_coefficient_large_value_from_doctest():
    """Tests the large value provided in the doctest."""
    expected_value = 5054949849935535817667719165973249533761635252733275327088189563256013971725761702359997954491403585396607971745777019273390505201262259748208640
    n = 500
    k = 300
    assert recursive_binomial_coefficient(n, k) == expected_value