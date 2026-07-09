import pytest
from source_module import sentinel_linear_search

def test_sentinel_linear_search_finds_first_element():
    """Tests finding the first element in the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 0
    # Known correct value: sentinel_linear_search([0, 5, 7, 10, 15], 0) -> 0
    assert sentinel_linear_search(sequence, target) == 0

def test_sentinel_linear_search_finds_last_element():
    """Tests finding the last element in the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 15
    # Known correct value: sentinel_linear_search([0, 5, 7, 10, 15], 15) -> 4
    assert sentinel_linear_search(sequence, target) == 4

def test_sentinel_linear_search_finds_middle_element():
    """Tests finding an element in the middle of the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 5
    # Known correct value: sentinel_linear_search([0, 5, 7, 10, 15], 5) -> 1
    assert sentinel_linear_search(sequence, target) == 1

def test_sentinel_linear_search_not_found():
    """Tests the case where the target element is not present in the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 6
    # Doctest implies sentinel_linear_search([0, 5, 7, 10, 15], 6) should return None
    assert sentinel_linear_search(sequence, target) is None

def test_sentinel_linear_search_empty_sequence_not_found():
    """Tests searching in an empty sequence."""
    sequence = []
    target = 10
    # If sequence is empty, it appends target, searches, pops, and returns None if index == len(sequence)
    assert sentinel_linear_search(sequence, target) is None

def test_sentinel_linear_search_single_element_found():
    """Tests searching in a sequence with a single element where the target is found."""
    sequence = [42]
    target = 42
    assert sentinel_linear_search(sequence, target) == 0

def test_sentinel_linear_search_single_element_not_found():
    """Tests searching in a sequence with a single element where the target is not found."""
    sequence = [42]
    target = 100
    assert sentinel_linear_search(sequence, target) is None

def test_sentinel_linear_search_sequence_with_duplicates():
    """Tests searching in a sequence containing duplicate elements."""
    sequence = [5, 10, 5, 15]
    target = 5
    # The sentinel search finds the first occurrence it encounters after appending.
    # Sequence becomes [5, 10, 5, 15, 5]. Search for 5 finds it at index 0.
    assert sentinel_linear_search(sequence, target) == 0

def test_sentinel_linear_search_sequence_with_duplicates_last_occurrence():
    """Tests searching in a sequence with duplicates, targeting the last occurrence."""
    sequence = [5, 10, 5, 15]
    target = 15
    # Sequence becomes [5, 10, 5, 15, 15]. Search for 15 finds it at index 3.
    assert sentinel_linear_search(sequence, target) == 3