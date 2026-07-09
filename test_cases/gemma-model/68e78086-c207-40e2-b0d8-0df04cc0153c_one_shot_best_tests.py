import pytest
from source_module import reconstruct_queue

def test_reconstruct_queue_example_case():
    """Tests the reconstruction with the provided example input."""
    people = [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]
    expected_output = [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    result = reconstruct_queue(people)
    assert result == expected_output

def test_reconstruct_queue_simple_case():
    """Tests a simple case where sorting and insertion should be straightforward."""
    # Input: [[7,0], [5,0]]
    # Sorted by (-h, k): [7, 0], [5, 0] (since -7 < -5, or if h is equal, smaller k comes first, but here k=0 for both)
    # If h=7, k=0: queue.insert(0, [7, 0]) -> [[7, 0]]
    # If h=5, k=0: queue.insert(0, [5, 0]) -> [[5, 0], [7, 0]]
    people = [[7, 0], [5, 0]]
    expected_output = [[5, 0], [7, 0]]
    result = reconstruct_queue(people)
    assert result == expected_output

def test_reconstruct_queue_with_duplicates_height():
    """Tests a case where heights are the same, ensuring correct sorting by k."""
    # Input: [[6, 1], [6, 0]]
    # Sorting: (-6, 0) comes before (-6, 1) because 0 < 1. So, [6, 0], [6, 1]
    # 1. Insert [6, 0] at index 0: [[6, 0]]
    # 2. Insert [6, 1] at index 1: [[6, 0], [6, 1]]
    people = [[6, 1], [6, 0]]
    expected_output = [[6, 0], [6, 1]]
    result = reconstruct_queue(people)
    assert result == expected_output

def test_reconstruct_queue_boundary_case_max_k():
    """Tests a case where k is the maximum possible index (length of queue)."""
    # Input: [[1, 2]] (Queue length will be 1 initially, but sorting handles this)
    # If we assume the input list defines the final size, let's use a slightly larger set.
    # Input: [[10, 0], [1, 2]]
    # Sorting: (-10, 0) comes before (-1, 2). Order: [10, 0], [1, 2]
    # 1. Insert [10, 0] at index 0: [[10, 0]]
    # 2. Insert [1, 2] at index 2 (which is out of bounds for current length 1, list.insert handles this by appending if index > len)
    # Python list.insert(i, x) inserts x at position i. If i > len(list), it inserts at the end.
    # Initial: []
    # 1. Insert [10, 0] at 0: [[10, 0]]
    # 2. Insert [1, 2] at 2: [[10, 0], [1, 2]] (inserted at end)
    people = [[10, 0], [1, 2]]
    expected_output = [[10, 0], [1, 2]]
    result = reconstruct_queue(people)
    assert result == expected_output

def test_reconstruct_queue_empty_input():
    """Tests the behavior with an empty list of people."""
    people = []
    expected_output = []
    result = reconstruct_queue(people)
    assert result == expected_output

def test_reconstruct_queue_single_person():
    """Tests the behavior with a single person."""
    people = [[5, 0]]
    expected_output = [[5, 0]]
    result = reconstruct_queue(people)
    assert result == expected_output