import pytest
from source_module import *

def test_get_factors_n_equals_1():
    """Test get_factors for n=1, expecting an empty list."""
    assert get_factors(1) == []

def test_get_factors_prime_number():
    """Test get_factors for a prime number (37), expecting an empty list."""
    assert get_factors(37) == []

def test_get_factors_power_of_two_32():
    """Test get_factors for n=32, checking against the example output."""
    expected = [
        [2, 16],
        [2, 2, 8],
        [2, 2, 2, 4],
        [2, 2, 2, 2, 2]
    ]
    # Note: The order of combinations might depend on the implementation details,
    # but we check if the set of combinations matches. Since the implementation
    # uses recursion/stack, we check for set equality or sorted list equality if order matters.
    # Based on the example, the order seems specific.
    result = get_factors(32)
    # Sorting internal lists and then sorting the list of lists for robust comparison
    sorted_result = sorted([sorted(combo) for combo in result])
    sorted_expected = sorted([sorted(combo) for combo in expected])
    assert sorted_result == sorted_expected

def test_get_factors_composite_number_8():
    """Test get_factors for n=8, checking factor combinations."""
    # Factors of 8: 1, 2, 4, 8
    # Expected combinations based on logic (product of factors):
    # [2, 4] (8 = 2 * 4)
    # [2, 2, 2] (8 = 2 * 2 * 2)
    expected = [
        [2, 4],
        [2, 2, 2]
    ]
    result = get_factors(8)
    sorted_result = sorted([sorted(combo) for combo in result])
    sorted_expected = sorted([sorted(combo) for combo in expected])
    assert sorted_result == sorted_expected

def test_get_factors_composite_number_12():
    """Test get_factors for n=12."""
    # Factors of 12: 1, 2, 3, 4, 6, 12
    # Possible factorizations (product of factors):
    # [2, 6] (12 = 2 * 6)
    # [3, 4] (12 = 3 * 4)
    # [2, 2, 3] (12 = 2 * 2 * 3)
    # [2, 2, 2, 3] (12 = 2 * 2 * 2 * 3)
    expected = [
        [2, 6],
        [3, 4],
        [2, 2, 3],
        [2, 2, 2, 3]
    ]
    result = get_factors(12)
    sorted_result = sorted([sorted(combo) for combo in result])
    sorted_expected = sorted([sorted(combo) for combo in expected])
    assert sorted_result == sorted_expected

def test_get_factors_iterative1_n_equals_1():
    """Test get_factors_iterative1 for n=1."""
    assert get_factors_iterative1(1) == []

def test_get_factors_iterative1_n_equals_8():
    """Test get_factors_iterative1 for n=8."""
    # Based on the logic of get_factors, iterative1 should produce the same set of combinations.
    expected = [
        [2, 4],
        [2, 2, 2]
    ]
    result = get_factors_iterative1(8)
    sorted_result = sorted([sorted(combo) for combo in result])
    sorted_expected = sorted([sorted(combo) for combo in expected])
    assert sorted_result == sorted_expected

def test_get_factors_iterative2_n_equals_1():
    """Test get_factors_iterative2 for n=1."""