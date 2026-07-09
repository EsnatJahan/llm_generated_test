import pytest
from collections.abc import Hashable
from source_module import remove_duplicates

def test_remove_duplicates_list_with_duplicates():
    """Test removing duplicates from a list containing hashable and unhashable items."""
    input_array = [1, 1, 1, 2, 2, 3, 4, 4, "hey", "hey", "hello", True, True]
    expected_output = [1, 2, 3, 4, 'hey', 'hello']
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_list_no_duplicates():
    """Test case where the input array has no duplicates."""
    input_array = [1, 2, 3, 4, "a", "b"]
    expected_output = [1, 2, 3, 4, "a", "b"]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_empty_list():
    """Test case with an empty input list."""
    input_array = []
    expected_output = []
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_list_with_mixed_types():
    """Test case with a mix of hashable (int, str, bool) and unhashable (list) items."""
    # Note: Lists are unhashable. The logic checks if item is Hashable.
    # If item is not Hashable, it checks if it's already in new_array (list containment check).
    input_array = [1, "a", [1, 2], 1, "b", [1, 2], "a"]
    # Expected behavior:
    # 1 (hashable, new) -> [1]
    # "a" (hashable, new) -> [1, "a"]
    # [1, 2] (unhashable, new) -> [1, "a", [1, 2]]
    # 1 (hashable, seen) -> skip
    # "b" (hashable, new) -> [1, "a", [1, 2], "b"]
    # [1, 2] (unhashable, already in new_array) -> skip
    # "a" (hashable, seen) -> skip
    expected_output = [1, "a", [1, 2], "b"]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_all_unhashable():
    """Test case where all elements are unhashable (e.g., lists)."""
    # Since lists are unhashable, the logic falls into the 'else' block.
    # It checks if item is in new_array (list containment check).
    input_array = [[1], [2], [1], [3], [2]]
    expected_output = [[1], [2], [3]]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_all_hashable_duplicates():
    """Test case where all elements are hashable and all are duplicates."""
    input_array = [5, 5, 5, 5]
    expected_output = [5]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_single_element():
    """Test case with a single element in the array."""
    input_array = [42]
    expected_output = [42]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_with_different_hashable_types():
    """Test case with different hashable types (int, float, str)."""
    input_array = [1, 1.0, "1", 2, 2.0, "2"]
    # 1 (int) is seen. 1.0 (float) is different from 1 in set if Python treats them distinctly,
    # but since 1 == 1.0 in equality checks, the set handles this.
    # Let's trace:
    # 1 (Hashable, new) -> seen={1}, new_array=[1]
    # 1.0 (Hashable, 1.0 in seen? Yes, 1.0 == 1) -> skip
    # "1" (Hashable, new)