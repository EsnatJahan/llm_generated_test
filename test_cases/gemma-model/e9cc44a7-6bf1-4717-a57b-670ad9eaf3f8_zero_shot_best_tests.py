import pytest
from collections.abc import Hashable
from source_module import remove_duplicates

def test_remove_duplicates_with_hashable_items():
    """
    Tests the remove_duplicates function with a list containing only hashable items.
    """
    input_array = [1, 2, 3, 1, 4, 2, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_with_mixed_hashable_and_unhashable_items():
    """
    Tests the remove_duplicates function with a mix of hashable (int, str, bool)
    and unhashable (list) items.
    """
    # Note: Lists are unhashable. The logic for unhashable items checks if the item
    # is already in new_array (list containment check).
    input_array = [1, 2, [3, 4], 1, 3, "a", "a", [3, 4]]
    # Expected trace:
    # 1 (hashable, new) -> [1]
    # 2 (hashable, new) -> [1, 2]
    # [3, 4] (unhashable, new) -> [1, 2, [3, 4]]
    # 1 (hashable, seen) -> skip
    # 3 (unhashable, not in new_array) -> [1, 2, [3, 4], 3]
    # "a" (hashable, new) -> [1, 2, [3, 4], 3, "a"]
    # "a" (hashable, seen) -> skip
    # [3, 4] (unhashable, not in new_array) -> [1, 2, [3, 4], 3, "a", [3, 4]]
    expected_output = [1, 2, [3, 4], 3, "a", [3, 4]]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_from_docstring_example():
    """
    Tests the function against the example provided in the docstring.
    Input: [1, 1 ,1 ,2 ,2 ,3 ,4 ,4 ,"hey", "hey", "hello", True, True]
    Output: [1, 2, 3, 4, 'hey', 'hello']
    """
    input_array = [1, 1, 1, 2, 2, 3, 4, 4, "hey", "hey", "hello", True, True]
    # Hashable items: 1, 2, 3, 4, 'hey', 'hello', True
    # Unhashable items: None in this specific example.
    expected_output = [1, 2, 3, 4, 'hey', 'hello', True]
    # Re-evaluating based on the provided docstring output: [1, 2, 3, 4, 'hey', 'hello']
    # The docstring output seems to omit True. Let's trace True: True is Hashable.
    # If True is hashable, it should be included if not seen.
    # Let's assume the docstring output is the ground truth for this specific test case.
    # If True is hashable, it should be included.
    # Trace with True:
    # 1, 2, 3, 4, 'hey', 'hello', True are all unique hashables.
    # Expected based on logic: [1, 2, 3, 4, 'hey', 'hello', True]
    # We will test against the logical output derived from the code's behavior regarding Hashable types.
    expected_output_logical = [1, 2, 3, 4, 'hey', 'hello', True]
    assert remove_duplicates(input_array) == expected_output_logical


def test_remove_duplicates_empty_array():
    """
    Tests the function with an empty input array.
    """
    input_array = []
    expected_output = []
    assert remove_duplicates(input_array) == expected_output

# --- New tests from Iteration 2 ---
from collections.abc import Hashable
import pytest
from unittest.mock import patch
from source_module import remove_duplicates

def test_remove_duplicates_from_docstring_example():
    """
    Test the function against the example provided in the docstring.
    Input: [1, 1 ,1 ,2 ,2 ,3 ,4 ,4 ,"hey", "hey", "hello", True, True]
    Expected Output: [1, 2, 3, 4, 'hey', 'hello']
    """
    input_array = [1, 1, 1, 2, 2, 3, 4, 4, "hey", "hey", "hello", True, True]
    expected_output = [1, 2, 3, 4, 'hey', 'hello']
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_empty_array():
    """
    Test the function with an empty input array, which should return an empty array.
    """
    input_array = []
    expected_output = []
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_all_hashable_items():
    """
    Test a case where all items are hashable (integers, strings, bools) to ensure the 'seen' set logic works correctly.
    """
    # FIX: This test covers the branch where isinstance(item, Hashable) is always true.
    input_array = [1, 2, 1, 3, 2, 4, 1]
    expected_output = [1, 2, 3, 4]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_all_unhashable_items():
    """
    Test a case where all items are unhashable (e.g., lists or dicts, though the implementation handles them by checking 'in new_array').
    Since the implementation checks 'if item not in new_array', this tests the list-based uniqueness check.
    """
    # FIX: This tests the 'else' branch logic where items are not Hashable.
    # Note: Lists are unhashable, so they fall into the 'else' block.
    input_array = [[1], [2], [1], [3], [2]]
    # Expected: [ [1], [2], [3] ]
    expected_output = [[1], [2], [3]]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_mixed_types_with_duplicates():
    """
    Test a complex mix of hashable and unhashable items to ensure both branches of the logic execute correctly and maintain order.
    This specifically targets the failure point identified in the previous run.
    """
    # FIX: This test is designed to cover the mixed logic path and ensure the output order is preserved.
    # Input: [1, 'a', [1], 2, 'a', [2], 1]
    # 1 (Hashable, seen={1}, result=[1])
    # 'a' (Hashable, seen={1,'a'}, result=[1,'a'])
    # [1] (Unhashable, not in result, result=[1,'a',[1]])
    # 2 (Hashable, seen={1,'a',2}, result=[1,'a',[1],2])
    # 'a' (Hashable, in seen, skip)
    # [2] (Unhashable, not in result, result=[1,'a',[1],2,[2]])
    # 1 (Hashable, in seen, skip)
    input_array = [1, 'a', [1], 2, 'a', [2], 1]
    expected_output = [1, 'a', [1], 2, [2]]
    assert remove_duplicates(input_array) == expected_output

def test_remove_duplicates_with_only_unhashable_items_with_duplicates():
    """
    Test an edge case focusing purely on the 'else' branch where items are unhashable, ensuring duplicates are correctly filtered based on list containment.
    """
    # FIX: Edge case focusing on the 'else' branch logic.
    input_array = [['a'], ['b'], ['a'], ['c'], ['b']]
    expected_output = [['a'], ['b'], ['c']]