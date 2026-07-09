from __future__ import annotations
from itertools import combinations
import pytest
from source_module import combination_lists, generate_all_combinations, create_all_state

def test_combination_lists_standard_case():
    """Tests combination_lists with standard inputs (n=4, k=2) against known output."""
    expected = [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert combination_lists(n=4, k=2) == expected

def test_combination_lists_edge_case_k_equals_n():
    """Tests combination_lists when k equals n."""
    expected = [[1, 2, 3]]
    assert combination_lists(n=3, k=3) == expected

def test_combination_lists_edge_case_k_equals_1():
    """Tests combination_lists when k equals 1."""
    expected = [[1], [2], [3]]
    assert combination_lists(n=3, k=1) == expected

def test_combination_lists_edge_case_k_equals_0():
    """Tests combination_lists when k equals 0 (should return a list containing an empty list)."""
    # combinations(range(1, 2), 0) yields one empty tuple: ()
    expected = [[]]
    assert combination_lists(n=1, k=0) == expected

def test_combination_lists_edge_case_n_equals_1_k_equals_1():
    """Tests combination_lists for n=1, k=1."""
    expected = [[1]]
    assert combination_lists(n=1, k=1) == expected

def test_combination_lists_empty_set_n_equals_0_k_equals_0():
    """Tests combination_lists for n=0, k=0."""
    expected = [[]]
    assert combination_lists(n=0, k=0) == expected

def test_generate_all_combinations_standard_case():
    """Tests generate_all_combinations with standard inputs (n=4, k=2) against known output."""
    expected = [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert generate_all_combinations(n=4, k=2) == expected

def test_generate_all_combinations_edge_case_n_equals_0_k_equals_0():
    """Tests generate_all_combinations for n=0, k=0."""
    expected = [[]]
    assert generate_all_combinations(n=0, k=0) == expected

def test_generate_all_combinations_edge_case_k_equals_0():
    """Tests generate_all_combinations when k is 0 (n=1, k=0)."""
    expected = [[]]
    assert generate_all_combinations(n=1, k=0) == expected

def test_generate_all_combinations_edge_case_k_equals_n():
    """Tests generate_all_combinations when k equals n (n=3, k=3)."""
    expected = [[1, 2, 3]]
    assert generate_all_combinations(n=3, k=3) == expected

def test_generate_all_combinations_edge_case_k_equals_1():
    """Tests generate_all_combinations when k equals 1 (n=3, k=1)."""
    expected = [[1], [2], [3]]
    assert generate_all_combinations(n=3, k=1) == expected

def test_generate_all_combinations_boundary_case_n_equals_5_k_equals_4():
    """Tests generate_all_combinations for n=5, k=4 against known output."""
    expected = [[1, 2, 3, 4], [1, 2, 3, 5], [1, 2, 4, 5], [1, 3, 4, 5], [2, 3, 4, 5]]
    assert generate_all_combinations(n=5, k=4) == expected

def test_generate_all_combinations_boundary_case_n_equals_1_k_equals_1():
    """Tests generate_all_combinations for n=1, k=1."""
    expected = [[1]]

# --- New tests from Iteration 2 ---
from unittest.mock import call
from __future__ import annotations
from itertools import combinations
import pytest
from unittest.mock import patch
from source_module import combination_lists, generate_all_combinations, create_all_state

def test_create_all_state_base_case_k_equals_0():
    """
    FIX: Testing the base case where k=0 (level=0) to ensure an empty list is added to total_list.
    This covers the logic path leading to create_all_state(1, 0, 0, [], result := []).
    """
    result: list[list[int]] = []
    create_all_state(1, 0, 0, [], result=result)
    assert result == [[]]

def test_create_all_state_recursive_path_coverage():
    """
    FIX: Testing the recursive path to ensure coverage for the loop and recursive call,
    specifically targeting the logic around line 55 and 57 (the loop condition and recursive call).
    We use a small case to trace the recursion depth.
    """
    result: list[list[int]] = []
    # Tracing create_all_state(1, 2, 2, [], result := [])
    # level=2. Loop range(1, 2 - 2 + 2) -> range(1, 2). i=1.
    #   current_list = [1]
    #   call create_all_state(2, 2, 1, [1], result)
    #     level=1. Loop range(2, 2 - 1 + 2) -> range(2, 3). i=2.
    #       current_list = [1, 2]
    #       call create_all_state(3, 2, 0, [1, 2], result)
    #         level=0. total_list.append([1, 2]). return.
    #       current_list.pop() -> [1]
    #     current_list.pop() -> []
    #   current_list.pop() -> []
    # Expected result: [[1, 2]]
    create_all_state(1, 2, 2, [], result=result)
    assert result == [[1, 2]]

def test_generate_all_combinations_edge_case_n_equals_0_k_equals_0():
    """
    Testing the documented edge case generate_all_combinations(n=0, k=0) -> [[]].
    """
    expected = [[]]
    result = generate_all_combinations(n=0, k=0)
    assert result == expected

def test_generate_all_combinations_edge_case_k_equals_0():
    """
    Testing the documented edge case generate_all_combinations(n=1, k=0) -> [[]].
    """
    expected = [[]]
    result = generate_all_combinations(n=1, k=0)
    assert result == expected

def test_generate_all_combinations_edge_case_k_equals_n():
    """
    Testing the case where k equals n, e.g., generate_all_combinations(n=3, k=3) -> [[1, 2, 3]].
    """
    expected = [[1, 2, 3]]
    result = generate_all_combinations(n=3, k=3)
    assert result == expected

def test_generate_all_combinations_invalid_k_raises_value_error():
    """
    Testing that generate_all_combinations raises ValueError when k is negative,
    as documented in the doctests.
    """
    with pytest.raises(ValueError, match="k must not be negative"):
        generate_all_combinations(n=5, k=-1)

def test_generate_all_combinations_invalid_n_raises_value_error():
    """
    Testing that generate_all_combinations raises ValueError when n is negative,
    as documented in the doctests.
    """
    with pytest.raises(ValueError, match="n must not be negative"):
        generate_all_combinations(n=-1, k=10)

def test_generate_all_combinations_standard_case_n_4_k_2():
    """
    Testing a standard case to ensure correctness against combination_lists.
    This verifies the main backtracking logic path.
    """