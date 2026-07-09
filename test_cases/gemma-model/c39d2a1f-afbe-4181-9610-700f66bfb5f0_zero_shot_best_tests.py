import pytest
from source_module import sentinel_linear_search

def test_sentinel_linear_search_finds_first_element():
    """Tests finding the first element in the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 0
    expected_index = 0
    result = sentinel_linear_search(sequence, target)
    assert result == expected_index

def test_sentinel_linear_search_finds_last_element():
    """Tests finding the last element in the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 15
    expected_index = 4
    result = sentinel_linear_search(sequence, target)
    assert result == expected_index

def test_sentinel_linear_search_finds_middle_element():
    """Tests finding an element in the middle of the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 5
    expected_index = 1
    result = sentinel_linear_search(sequence, target)
    assert result == expected_index

def test_sentinel_linear_search_not_found():
    """Tests the case where the target element is not present in the sequence."""
    sequence = [0, 5, 7, 10, 15]
    target = 6
    # Based on the doctest example: sentinel_linear_search([0, 5, 7, 10, 15], 6)
    # The expected result for not found should be None.
    result = sentinel_linear_search(sequence, target)
    assert result is None

def test_sentinel_linear_search_empty_sequence_not_found():
    """Tests searching in an empty sequence."""
    sequence = []
    target = 5
    # If sequence is empty, appending target makes it [5]. Search finds it at index 0.
    # Then popping makes it []. index will be 0. len(sequence) is 0. 0 == 0, returns None.
    result = sentinel_linear_search(sequence, target)
    assert result is None

def test_sentinel_linear_search_single_element_found():
    """Tests searching in a sequence with a single element where the target is found."""
    sequence = [42]
    target = 42
    expected_index = 0
    result = sentinel_linear_search(sequence, target)
    assert result == expected_index

def test_sentinel_linear_search_single_element_not_found():
    """Tests searching in a sequence with a single element where the target is not found."""
    sequence = [42]
    target = 100
    # Sequence becomes [42, 100]. Loop runs once. index becomes 1.
    # sequence.pop() makes it [42]. index (1) == len(sequence) (1). Returns None.
    result = sentinel_linear_search(sequence, target)
    assert result is None

def test_sentinel_linear_search_with_duplicates():
    """Tests searching in a sequence containing duplicate elements."""
    sequence = [1, 5, 5, 10]
    target = 5
    # The sentinel algorithm finds the first occurrence after insertion.
    # Sequence becomes [1, 5, 5, 10, 5].
    # Index stops at 1 (first 5).
    expected_index = 1
    result = sentinel_linear_search(sequence, target)
    assert result == expected_index

def test_sentinel_linear_search_target_at_end_with_duplicates():
    """Tests searching for a target that is the last element, even with duplicates."""
    sequence = [1, 5, 5, 10]
    target = 10
    expected_index = 3
    result = sentinel_linear_search(sequence, target)
    assert result == expected_index

def test_sentinel_linear_search_negative_numbers():
    """Tests searching with negative numbers in the sequence."""
    sequence = [-5, -2, 0, 5]
    target = -2
    expected_index = 1
    result = sentinel_linear_search(sequence, target)
    assert result == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import sentinel_linear_search

def test_doctest_case_found_at_start():
    """Test case derived from doctest: searching for the first element (0)."""
    # FIX: Verifying the first doctest example explicitly.
    sequence = [0, 5, 7, 10, 15]
    target = 0
    assert sentinel_linear_search(sequence, target) == 0

def test_doctest_case_found_at_end():
    """Test case derived from doctest: searching for the last element (15)."""
    # FIX: Verifying the second doctest example explicitly.
    sequence = [0, 5, 7, 10, 15]
    target = 15
    assert sentinel_linear_search(sequence, target) == 4

def test_doctest_case_found_in_middle():
    """Test case derived from doctest: searching for an element in the middle (5)."""
    # FIX: Verifying the third doctest example explicitly.
    sequence = [0, 5, 7, 10, 15]
    target = 5
    assert sentinel_linear_search(sequence, target) == 1

def test_doctest_case_not_found():
    """
    Test case derived from doctest: searching for an element not present (6).
    The doctest implies the result should be None, as the function returns None if not found.
    """
    # FIX: Verifying the fourth doctest example.
    sequence = [0, 5, 7, 10, 15]
    target = 6
    assert sentinel_linear_search(sequence, target) is None

def test_target_is_first_element_with_duplicates():
    """
    Test case: Sequence with duplicates, searching for the first element.
    This tests if the sentinel mechanism handles duplicates correctly.
    """
    # FIX: Edge case testing duplicates.
    sequence = [5, 5, 10, 15]
    target = 5
    # Expected index is 0, as the search stops at the first match found after insertion.
    assert sentinel_linear_search(sequence, target) == 0

def test_target_is_last_element_with_duplicates():
    """
    Test case: Sequence with duplicates, searching for the last element.
    This tests if the sentinel mechanism correctly finds the last occurrence.
    """
    # FIX: Edge case testing duplicates.
    sequence = [0, 5, 7, 10, 15, 15]
    target = 15
    # The search should find the last 15 at index 5.
    assert sentinel_linear_search(sequence, target) == 5

def test_target_not_present_in_sparse_sequence():
    """
    Test case: Searching for a target that is not in a sparse sequence.
    This ensures the function correctly returns None when the target is absent.
    """
    # FIX: Robustness test for a sequence where the target is missing.
    sequence = [1, 3, 5, 7, 9]
    target = 4
    assert sentinel_linear_search(sequence, target) is None

def test_empty_sequence_not_found():
    """
    Test case: Searching in an empty sequence.
    This tests the boundary condition for an empty input list.
    """
    # FIX: Boundary condition test for empty list.
    sequence = []
    target = 10
    assert sentinel_linear_search(sequence, target) is None

def test_single_element_found():
    """
    Test case: Sequence with a single element, where the target is found.
    """
    # FIX: Boundary condition test for single element found.
    sequence = [42]
    target = 42
    assert sentinel_linear_search(sequence, target) == 0

def test_single_element_not_found():
    """
    Test case: Sequence with a single element, where the target is not found.
    """
    # FIX: Boundary condition test for single element not found.
    sequence = [42]
    target = 100
    assert sentinel_linear_search(sequence, target) is None