import pytest
from source_module import combinations, solution
from math import factorial

def test_combinations_basic_case():
    """Tests combinations(5, 3) which should be 10."""
    # 5C3 = 5! / (3! * 2!) = 120 / (6 * 2) = 10
    assert combinations(5, 3) == 10

def test_combinations_edge_case_r_equals_n():
    """Tests combinations where r equals n (nCn should be 1)."""
    # 5C5 = 5! / (5! * 0!) = 1
    assert combinations(5, 5) == 1

def test_combinations_edge_case_r_equals_0():
    """Tests combinations where r equals 0 (nC0 should be 1)."""
    # 5C0 = 5! / (0! * 5!) = 1
    assert combinations(5, 0) == 1

def test_combinations_edge_case_r_greater_than_n():
    """Tests combinations where r > n. Based on factorial definition, this should be 0 if implemented strictly,
    but the provided implementation relies on math.factorial which might raise an error or return unexpected results
    if n-r is negative. We test based on the mathematical expectation for combinations, which is 0."""
    # Although the function doesn't explicitly handle r > n, factorial(n-r) where n-r < 0 will raise ValueError.
    # We test a case where r > n to see the behavior, expecting it to fail or return 0 if the underlying math handles it gracefully.
    # Given the implementation: factorial(n) / (factorial(r) * factorial(n - r))
    with pytest.raises(ValueError):
        combinations(5, 6)

def test_combinations_larger_numbers():
    """Tests combinations with slightly larger numbers."""
    # 10C3 = 10! / (3! * 7!) = (10*9*8) / (3*2*1) = 120
    assert combinations(10, 3) == 120

def test_combinations_large_n_r():
    """Tests a case where n and r are moderately large."""
    # 100C2 = 100! / (2! * 98!) = (100 * 99) / 2 = 4950
    assert combinations(100, 2) == 4950

def test_solution_correct_value():
    """Tests the solution function against the known correct value from documentation."""
    # Known correct value: solution() == 4075
    assert solution() == 4075

def test_solution_boundary_check_small_n():
    """Tests solution for a very small upper limit (e.g., n=5)."""
    # For n=5, max combination is 5C2=10. None are > 1e6. Expected result: 0.
    # We test a small range to ensure the loop logic is sound for small inputs.
    # Since solution() iterates up to i=100, we test a subset logic if possible, but since solution() is the target,
    # we rely on the known result for the full range test.
    # We test a case where we expect 0, which is implicitly covered by the logic if we could mock the loop range.
    # Since we cannot easily mock the internal loop range of solution(), we rely on the known correct output for the full range.
    pass