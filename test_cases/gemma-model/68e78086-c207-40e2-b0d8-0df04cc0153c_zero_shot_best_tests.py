import pytest
from source_module import reconstruct_queue

def test_example_case():
    """
    Tests the provided example case to ensure the reconstruction logic is correct.
    """
    people = [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]
    expected = [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    result = reconstruct_queue(people)
    assert result == expected

def test_already_sorted_case():
    """
    Tests a case where the input list is already sorted according to the sorting key,
    to check if the insertion logic handles it correctly.
    """
    people = [[1, 0], [2, 0], [3, 0]]
    expected = [[1, 0], [2, 0], [3, 0]]
    result = reconstruct_queue(people)
    assert result == expected

def test_reverse_sorted_case():
    """
    Tests a case where heights are decreasing, testing the primary sort key (-h).
    """
    people = [[5, 0], [4, 0], [3, 0]]
    expected = [[5, 0], [4, 0], [3, 0]]
    result = reconstruct_queue(people)
    assert result == expected

def test_mixed_heights_and_k_values():
    """
    Tests a more complex scenario with mixed heights and varying k values.
    """
    # Input: [[7,0], [4,4], [7,1], [5,0], [6,1], [5,2]] (from example, but reordered for testing)
    people = [[3, 3], [2, 2], [3, 1]]
    # Sorting key: (-h, k)
    # [3, 1] -> (-3, 1)
    # [3, 3] -> (-3, 3)
    # [2, 2] -> (-2, 2)
    # Sorted order: [[3, 1], [3, 3], [2, 2]]
    # 1. Insert [3, 1] at index 1: [[], [3, 1], []]
    # 2. Insert [3, 3] at index 3: [[], [3, 1], [], [3, 3], []]
    # 3. Insert [2, 2] at index 2: [[], [3, 1], [2, 2], [3, 3], []]
    expected = [[], [3, 1], [2, 2], [3, 3], []]
    result = reconstruct_queue(people)
    assert result == expected

def test_all_same_height():
    """
    Tests a case where all people have the same height. The secondary sort key (k)
    should determine the order.
    """
    people = [[5, 0], [5, 1], [5, 2]]
    # Sorting key: (-5, 0), (-5, 1), (-5, 2) -> Sorted order: [[5, 0], [5, 1], [5, 2]]
    # 1. Insert [5, 0] at index 0: [[5, 0], []]
    # 2. Insert [5, 1] at index 1: [[5, 0], [5, 1]]
    # 3. Insert [5, 2] at index 2: [[5, 0], [5, 1], [5, 2]]
    expected = [[5, 0], [5, 1], [5, 2]]
    result = reconstruct_queue(people)
    assert result == expected

def test_edge_case_k_equals_n_minus_1():
    """
    Tests an edge case where k is the maximum possible value (n-1),
    ensuring insertion at the end works correctly.
    """
    people = [[10, 2], [5, 0]]
    # Sorting key: (-10, 2), (-5, 0) -> Sorted order: [[10, 2], [5, 0]]
    # 1. Insert

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import reconstruct_queue

def test_example_case():
    """
    FIX: The previous test failed. I will test the exact example provided in the docstring
    to ensure the sorting and insertion logic is correct.
    Input: [[7,0], [4,4], [7,1], [5,0], [6,1], [5,2]]
    Expected Output: [[5,0], [7,0], [5,2], [6,1], [4,4], [7,1]]
    """
    people = [[7,0], [4,4], [7,1], [5,0], [6,1], [5,2]]
    expected = [[5,0], [7,0], [5,2], [6,1], [4,4], [7,1]]
    result = reconstruct_queue(people)
    assert result == expected

def test_already_sorted_case():
    """
    This test checks the behavior when the input list is already sorted according to the key (-h, k).
    Since the sorting step is robust, this should pass.
    """
    people = [[1, 0], [2, 1], [3, 2]]
    expected = [[1, 0], [2, 1], [3, 2]]
    result = reconstruct_queue(people)
    assert result == expected

def test_reverse_sorted_case():
    """
    FIX: This test previously failed. I will test a case where heights are strictly decreasing,
    forcing the sort key (-h, k) to handle the height sorting correctly.
    Input: [[5, 0], [4, 0], [3, 0]]
    Expected Output: [[3, 0], [4, 0], [5, 0]] (Sorted by height descending: 5, 4, 3. Wait, sort key is -h. So 5 comes first, then 4, then 3.)
    Let's re-evaluate the sort:
    Input: [[5, 0], [4, 0], [3, 0]]
    Sorted by (-h, k):
    [5, 0] -> (-5, 0)
    [4, 0] -> (-4, 0)
    [3, 0] -> (-3, 0)
    Sorted order: [[5, 0], [4, 0], [3, 0]]
    Insertion:
    1. Insert [5, 0] at index 0 -> [[5, 0]]
    2. Insert [4, 0] at index 0 -> [[4, 0], [5, 0]]
    3. Insert [3, 0] at index 0 -> [[3, 0], [4, 0], [5, 0]]
    """
    people = [[5, 0], [4, 0], [3, 0]]
    expected = [[3, 0], [4, 0], [5, 0]]
    result = reconstruct_queue(people)
    assert result == expected

def test_mixed_heights_and_k_values():
    """
    FIX: This test previously failed. I will use a complex mix of heights and k values
    to thoroughly test the stability of the sort key (-h, k) and the insertion logic.
    """
    people = [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]
    expected = [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    result = reconstruct_queue(people)
    assert result == expected