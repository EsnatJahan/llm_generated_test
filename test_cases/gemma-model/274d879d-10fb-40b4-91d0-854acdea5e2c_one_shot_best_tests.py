import pytest
from source_module import two_sum, two_sum1, two_sum2

def test_two_sum_example_case():
    """Tests two_sum with the example case provided in the docstring."""
    numbers = [2, 7, 11, 15]
    target = 9
    # Expected output: index1 = 1 (for 2), index2 = 2 (for 7) -> [1+1, 2+1] = [2, 3] if 0-based indexing was returned, but docstring says index1=1, index2=2 (1-based)
    # numbers[0]=2, numbers[1]=7. 2+7=9. Indices are 1 and 2 (1-based).
    assert two_sum(numbers, target) == [1, 2]

def test_two_sum_normal_case():
    """Tests two_sum with a standard case."""
    numbers = [1, 3, 4, 6, 8]
    target = 10
    # 4 + 6 = 10. Indices are 3 and 4 (1-based).
    assert two_sum(numbers, target) == [3, 4]

def test_two_sum_case_with_larger_numbers():
    """Tests two_sum with larger numbers."""
    numbers = [10, 20, 30, 40, 50]
    target = 70
    # 20 + 50 = 70. Indices are 2 and 5 (1-based).
    assert two_sum(numbers, target) == [2, 5]

def test_two_sum_edge_case_target_at_ends():
    """Tests two_sum where the solution involves the first and last elements."""
    numbers = [1, 5, 10, 15]
    target = 16
    # 1 + 15 = 16. Indices are 1 and 4 (1-based).
    assert two_sum(numbers, target) == [1, 4]

def test_two_sum_edge_case_target_in_middle():
    """Tests two_sum where the solution is in the middle."""
    numbers = [2, 7, 11, 15]
    target = 18
    # 7 + 11 = 18. Indices are 2 and 3 (1-based).
    assert two_sum(numbers, target) == [2, 3]

def test_two_sum_empty_list_returns_none():
    """Tests two_sum with an empty list, expecting None."""
    numbers = []
    target = 10
    assert two_sum(numbers, target) is None

def test_two_sum_no_solution_returns_none():
    """Tests two_sum where no pair sums up to the target."""
    numbers = [1, 2, 3, 4]
    target = 100
    assert two_sum(numbers, target) is None

def test_two_sum1_example_case():
    """Tests two_sum1 with the example case provided in the docstring."""
    numbers = [2, 7, 11, 15]
    target = 9
    # 2 + 7 = 9. Indices: 1-based.
    assert two_sum1(numbers, target) == [1, 2]

def test_two_sum1_normal_case():
    """Tests two_sum1 with a standard case."""
    numbers = [1, 3, 4, 6, 8]
    target = 10
    # 4 + 6 = 10. Indices: 3 and 4 (1-based).
    assert two_sum1(numbers, target) == [3, 4]

def test_two_sum1_case_with_duplicates_if_allowed_by_logic():
    """
    Tests two_sum1. Since the logic stores the *first* index encountered,
    it should handle duplicates correctly based on the problem constraints
    (assuming the input list is sorted, duplicates are possible).
    """
    numbers = [3, 3, 4, 5]
    target = 6
    # 3 + 3 = 6.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import two_sum, two_sum1, two_sum2

def test_two_sum_binary_search_target_at_ends():
    """
    Test two_sum with an example where the target is formed by the first and last elements.
    This covers boundary conditions for the binary search logic.
    """
    numbers = [1, 5, 10, 15]
    target = 16
    # Expected: 1 (index 1) + 15 (index 4) = 16. Indices should be 2 and 4.
    assert two_sum(numbers, target) == [2, 4]

def test_two_sum_binary_search_target_in_middle():
    """
    Test two_sum where the required pair is in the middle of the array,
    ensuring the binary search correctly converges.
    """
    numbers = [2, 7, 11, 15]
    target = 9
    # Expected: 2 (index 1) + 7 (index 2) = 9. Indices should be 1+1=2, 2+1=3. Wait, docstring says index1=1, index2=2 (1-based).
    # numbers[0]=2, numbers[1]=7. Indices 1 and 2.
    assert two_sum(numbers, target) == [1, 2]

def test_two_sum_binary_search_with_duplicate_values_in_target_search():
    """
    Test two_sum where the required second value might be found multiple times,
    ensuring the binary search correctly finds the required index based on the loop structure.
    """
    numbers = [3, 3, 4, 5]
    target = 6
    # Expected: 3 (index 1) + 3 (index 2) = 6. Indices should be 1 and 2.
    assert two_sum(numbers, target) == [1, 2]

def test_two_sum_binary_search_no_solution_returns_none():
    """
    Test two_sum when no pair sums up to the target, ensuring it returns None.
    This covers the case where the loop completes without finding a match.
    """
    numbers = [1, 2, 3, 4]
    target = 10
    assert two_sum(numbers, target) is None

def test_two_sum1_hash_table_example_case():
    """
    Test two_sum1 with a standard case to ensure hash table logic works correctly.
    """
    numbers = [2, 7, 11, 15]
    target = 9
    # Expected: 2 (index 1) + 7 (index 2) = 9. Indices should be 1 and 2.
    assert two_sum1(numbers, target) == [1, 2]

def test_two_sum1_hash_table_with_duplicates():
    """
    Test two_sum1 when the input array contains duplicate numbers,
    ensuring the hash map correctly stores the index of the *first* occurrence
    and finds the required pair.
    """
    numbers = [3, 3, 4, 5]
    target = 6
    # When processing 3 at index 0, target-num=3 is not in dic. dic[3]=0.
    # When processing 3 at index 1, target-num=3 is in dic. Returns [dic[3]+1, 1+1] = [0+1, 2] = [1, 2].
    assert two_sum1(numbers, target) == [1, 2]

def test_two_sum2_two_pointers_found_at_ends():
    """
    Test two_sum2 where the solution involves the smallest and largest elements.
    This tests the initial state and the first successful match.
    """
    numbers = [1, 2, 10, 11]
    target = 12
    # Expected: 1 (index 1) + 11 (index 4) = 12. Indices should be 1 and 4.
    assert two_sum2(numbers, target) == [1, 4]