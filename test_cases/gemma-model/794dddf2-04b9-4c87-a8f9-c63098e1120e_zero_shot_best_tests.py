from functools import lru_cache
import pytest
from source_module import unique_prime_factors, upf_len, equality, run, solution

def test_unique_prime_factors_basic():
    """Test unique_prime_factors with a simple number (14)."""
    # Based on doctest: sorted(set(unique_prime_factors(14))) == [2, 7]
    result = unique_prime_factors(14)
    assert sorted(list(result)) == [2, 7]

def test_unique_prime_factors_composite():
    """Test unique_prime_factors with a number with multiple factors (644)."""
    # Based on doctest: sorted(set(unique_prime_factors(644))) == [2, 7, 23]
    result = unique_prime_factors(644)
    assert sorted(list(result)) == [2, 7, 23]

def test_unique_prime_factors_prime():
    """Test unique_prime_factors with a prime number."""
    result = unique_prime_factors(13)
    assert sorted(list(result)) == [13]

def test_unique_prime_factors_power_of_prime():
    """Test unique_prime_factors with a power of a prime (8)."""
    result = unique_prime_factors(8)
    assert sorted(list(result)) == [2]

def test_upf_len_memoization():
    """Test upf_len for a known value (14) and check memoization effect (implicitly)."""
    # Based on doctest: upf_len(14) == 2
    assert upf_len(14) == 2

def test_upf_len_different_values():
    """Test upf_len for different inputs."""
    # 15 = 3 * 5 (2 factors)
    assert upf_len(15) == 2
    # 646 = 2 * 17 * 19 (3 factors)
    assert upf_len(646) == 3
    # 1 (0 factors)
    assert upf_len(1) == 0

def test_equality_all_different():
    """Test equality with all distinct elements (False)."""
    assert equality([1, 2, 3, 4]) is False

def test_equality_all_same():
    """Test equality with all identical elements (True)."""
    assert equality([2, 2, 2, 2]) is True

def test_equality_mixed_elements():
    """Test equality with mixed elements (False)."""
    assert equality([1, 2, 3, 2, 1]) is False

def test_equality_empty_list():
    """Test equality with an empty list (True, len(set([])) == 0)."""
    assert equality([]) is True

def test_run_known_case_n_equals_3():
    """Test run function with n=3, expecting the known result [644, 645, 646]."""
    expected = [644, 645, 646]
    result = run(3)
    assert result == expected

def test_run_n_equals_4_solution_check():
    """Test run function with n=4, checking if the first element of the result matches the expected solution."""
    # Based on solution() -> 134043, which is the first element of run(4)
    expected_first = 134043
    result = run(4)
    assert result[0] == expected_first
    # We don't check the full list length here, just the first element as per solution() usage.

def test_solution_default_case():
    """Test solution() with default n=4, expecting the known solution."""
    # Based on doctest: solution() == 134043
    assert solution() == 134043

def test_solution_custom_n_case():
    """Test solution() with a custom n value (e.g., n=3) to ensure run is called correctly."""
    # If run(3) returns [644, 645, 646], solution(3) should return 644.
    # We must trace run(3) -> [644