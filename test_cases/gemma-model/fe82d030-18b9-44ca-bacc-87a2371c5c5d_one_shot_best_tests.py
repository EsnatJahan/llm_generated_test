import pytest
from source_module import binomial_coefficient, catalan_number, factorial, binary_tree_count

def test_binomial_coefficient_known_value():
    """Tests binomial_coefficient with a known value from documentation."""
    assert binomial_coefficient(4, 2) == 6

def test_binomial_coefficient_symmetry():
    """Tests binomial_coefficient using the symmetry property C(n, k) = C(n, n-k)."""
    # C(5, 3) should equal C(5, 2) = 10
    assert binomial_coefficient(5, 3) == 10

def test_binomial_coefficient_edge_case_k_zero():
    """Tests binomial_coefficient when k is 0."""
    # C(n, 0) should be 1
    assert binomial_coefficient(10, 0) == 1

def test_binomial_coefficient_edge_case_k_n():
    """Tests binomial_coefficient when k equals n."""
    # C(n, n) should be 1
    assert binomial_coefficient(7, 7) == 1

def test_binomial_coefficient_edge_case_n_zero():
    """Tests binomial_coefficient when n is 0."""
    # C(0, 0) should be 1
    assert binomial_coefficient(0, 0) == 1

def test_binomial_coefficient_larger_numbers():
    """Tests binomial_coefficient with slightly larger inputs."""
    # C(6, 3) = 20
    assert binomial_coefficient(6, 3) == 20

def test_catalan_number_known_values():
    """Tests catalan_number against known values from documentation."""
    assert catalan_number(5) == 42
    assert catalan_number(6) == 132

def test_catalan_number_small_inputs():
    """Tests catalan_number for small node counts."""
    # C(0) = 1 (Implied, as C(n) = C(2n, n) / (n+1). C(0) = C(0, 0) / 1 = 1)
    assert catalan_number(0) == 1
    # C(1) = C(2, 1) / 2 = 2 / 2 = 1
    assert catalan_number(1) == 1
    # C(2) = C(4, 2) / 3 = 6 / 3 = 2
    assert catalan_number(2) == 2
    # C(3) = C(6, 3) / 4 = 20 / 4 = 5 (Integer division check)
    assert catalan_number(3) == 5

def test_catalan_number_larger_input():
    """Tests catalan_number for a slightly larger input."""
    # C(4) = C(8, 4) / 5 = 70 / 5 = 14
    assert catalan_number(4) == 14

def test_factorial_positive_integers():
    """Tests factorial function for small positive integers."""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(3) == 6
    assert factorial(5) == 120

def test_factorial_larger_positive_integer():
    """Tests factorial function for a moderately larger positive integer."""
    # 7! = 5040
    assert factorial(7) == 5040

def test_factorial_negative_input_raises_value_error():
    """Tests that factorial raises a ValueError for negative inputs."""
    with pytest.raises(ValueError) as excinfo:
        factorial(-1)
    assert "factorial() not defined for negative values" in str(excinfo.value)

def test_binary_tree_count_known_values():
    """Tests binary_tree_count against known values from documentation."""
    assert binary_tree_count(5) == 5040
    assert binary_tree_count(6) == 95040

def test_binary_tree_count_zero_nodes():
    """Tests binary_tree_count for 0 nodes."""
    # binary_tree_count(0) = catalan_number(0) * factorial(0) = 1 * 1 = 1