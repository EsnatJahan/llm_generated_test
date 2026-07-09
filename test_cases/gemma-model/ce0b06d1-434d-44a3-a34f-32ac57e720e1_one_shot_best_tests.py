from __future__ import annotations
from itertools import combinations
import pytest
from source_module import combination_lists, generate_all_combinations, create_all_state

def test_combination_lists_standard_case():
    """Tests combination_lists for a standard case (n=4, k=2) based on doctest."""
    expected = [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert combination_lists(n=4, k=2) == expected

def test_combination_lists_edge_case_k_equals_n():
    """Tests combination_lists when k equals n."""
    # Combination of 1..3 taken 3 times: [[1, 2, 3]]
    assert combination_lists(n=3, k=3) == [[1, 2, 3]]

def test_combination_lists_edge_case_k_equals_0():
    """Tests combination_lists when k is 0."""
    # Combination of 1..1 taken 0 times: [[]]
    assert combination_lists(n=1, k=0) == [[]]

def test_combination_lists_edge_case_n_equals_1_k_1():
    """Tests combination_lists for n=1, k=1."""
    assert combination_lists(n=1, k=1) == [[1]]

def test_combination_lists_edge_case_n_equals_0_k_0():
    """Tests combination_lists for n=0, k=0."""
    assert combination_lists(n=0, k=0) == [[]]

def test_generate_all_combinations_standard_case():
    """Tests generate_all_combinations for a standard case (n=4, k=2) based on doctest."""
    expected = [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert generate_all_combinations(n=4, k=2) == expected

def test_generate_all_combinations_n_3_k_3():
    """Tests generate_all_combinations for n=3, k=3."""
    expected = [[1, 2, 3]]
    assert generate_all_combinations(n=3, k=3) == expected

def test_generate_all_combinations_n_3_k_1():
    """Tests generate_all_combinations for n=3, k=1."""
    expected = [[1], [2], [3]]
    assert generate_all_combinations(n=3, k=1) == expected

def test_generate_all_combinations_n_1_k_0():
    """Tests generate_all_combinations for n=1, k=0."""
    expected = [[]]
    assert generate_all_combinations(n=1, k=0) == expected

def test_generate_all_combinations_n_1_k_1():
    """Tests generate_all_combinations for n=1, k=1."""
    expected = [[1]]
    assert generate_all_combinations(n=1, k=1) == expected

def test_generate_all_combinations_n_5_k_4():
    """Tests generate_all_combinations for n=5, k=4 based on doctest."""
    expected = [[1, 2, 3, 4], [1, 2, 3, 5], [1, 2, 4, 5], [1, 3, 4, 5], [2, 3, 4, 5]]
    assert generate_all_combinations(n=5, k=4) == expected

def test_generate_all_combinations_n_0_k_0():
    """Tests generate_all_combinations for n=0, k=0 based on doctest."""
    expected = [[]]
    assert generate_all_combinations(n=0, k=0) == expected

def test_generate_all_combinations_invalid_k_negative():
    """Tests that generate_all_combinations raises ValueError when k is negative."""
    with pytest.raises(ValueError, match="k must not be negative"):
        generate_all_combinations(n=10, k=-1)