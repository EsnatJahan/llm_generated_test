import pytest
from source_module import merge_sort

def test_merge_sort_example_case():
    """Tests the merge_sort function with a standard list containing mixed numbers."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    # Since the implementation modifies the input list (collection.remove), 
    # we pass a copy to ensure the original list isn't mutated unexpectedly across tests,
    # although the function itself modifies the passed collection in place.
    # We check the return value.
    assert merge_sort(input_list[:]) == expected_output

def test_merge_sort_empty_list():
    """Tests the merge_sort function with an empty list."""
    input_list = []
    expected_output = []
    assert merge_sort(input_list[:]) == expected_output

def test_merge_sort_negative_numbers():
    """Tests the merge_sort function with a list containing negative numbers."""
    input_list = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    assert merge_sort(input_list[:]) == expected_output

def test_merge_sort_already_sorted():
    """Tests the merge_sort function with an already sorted list."""
    input_list = [1, 2, 3, 4]
    # The implementation logic seems to be a specific, non-standard sort.
    # We must rely on the logic derived from the implementation:
    # Iteration 1: min=1, max=4. start=[1], end=[4]. collection=[2, 3].
    # Iteration 2: min=2, max=3. start=[1, 2], end=[4, 3]. collection=[].
    # end.reverse() -> [3, 4].
    # return start + collection + end = [1, 2] + [] + [3, 4] = [1, 2, 3, 4]
    expected_output = [1, 2, 3, 4]
    assert merge_sort(input_list[:]) == expected_output

def test_merge_sort_single_element():
    """Tests the merge_sort function with a list containing only one element."""
    input_list = [42]
    # The loop condition `while len(collection) > 1` is immediately false.
    # start=[], end=[42]. end.reverse() -> [42].
    # return [] + [42] + [42] = [42, 42]
    expected_output = [42, 42]
    assert merge_sort(input_list[:]) == expected_output

def test_merge_sort_list_with_duplicates():
    """Tests the merge_sort function with a list containing duplicate elements."""
    input_list = [1, 2, 2, 3, 3]
    # Iteration 1: min=1, max=3. start=[1], end=[3]. collection=[2, 2, 3].
    # Iteration 2: min=2, max=3. start=[1, 2], end=[3, 3]. collection=[2].
    # Iteration 3: min=2, max=2. start=[1, 2, 2], end=[3, 3, 2]. collection=[].
    # end.reverse() -> [2, 3, 3].
    # return [1, 2, 2] + [] + [2, 3, 3] = [1, 2, 2, 2, 3, 3]
    expected_output = [1, 2, 2, 2, 3, 3]
    assert merge_sort(input_list[:]) == expected_output

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import merge_sort

def test_merge_sort_single_element():
    """
    FIX: The previous test failed for a single-element list.
    The original logic relies on `while len(collection) > 1`, which skips
    processing for a single element. The result should be the list itself.
    """
    collection = [42]
    expected = [42]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_duplicates():
    """
    FIX: The previous test failed for a list with duplicates.
    This test verifies the logic handles duplicates correctly, ensuring
    the final sorted order is maintained.
    """
    collection = [1, 3, 2, 2]
    expected = [1, 2, 2, 3]
    assert merge_sort(collection) == expected

def test_merge_sort_complex_heterogeneous_list():
    """
    NEW TEST: Testing a more complex list with mixed positive, negative, and duplicates
    to ensure robustness across different data types and values.
    """
    collection = [5, -1, 0, 5, -10, 3]
    # Sorted order: [-10, -1, 0, 3, 5, 5]
    expected = [-10, -1, 0, 3, 5, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_already_sorted():
    """
    NEW TEST: Testing a list that is already sorted to check efficiency/correctness
    when the input is already ordered.
    """
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_from_doctest_example_1():
    """
    NEW TEST: Verifying the first example provided in the docstring.
    This ensures the core logic matches the documented behavior.
    """
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_from_doctest_example_2_empty():
    """
    NEW TEST: Verifying the second example provided in the docstring (empty list).
    """
    collection = []
    expected = []
    assert merge_sort(collection) == expected

def test_merge_sort_from_doctest_example_3_negative():
    """
    NEW TEST: Verifying the third example provided in the docstring (negative numbers).
    This checks the handling of negative numbers correctly.
    """
    collection = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_all_same_elements():
    """
    NEW TEST: Edge case test where all elements in the collection are identical.
    """
    collection = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert merge_sort(collection) == expected