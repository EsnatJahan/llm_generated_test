from collections.abc import Iterable
import pytest
from source_module import flatten, flatten_iter

def test_flatten_empty_list():
    """Test flattening an empty list."""
    input_arr = []
    expected = []
    assert flatten(input_arr) == expected

def test_flatten_flat_list():
    """Test flattening a list that contains only non-iterable elements."""
    input_arr = [1, 2, 3, "a", 4.5]
    expected = [1, 2, 3, "a", 4.5]
    assert flatten(input_arr) == expected

def test_flatten_simple_nested_list():
    """Test flattening a simple nested list."""
    input_arr = [1, [2, 3], 4, [5, [6]]]
    expected = [1, 2, 3, 4, 5, 6]
    assert flatten(input_arr) == expected

def test_flatten_deeply_nested_list():
    """Test flattening a deeply nested list."""
    input_arr = [1, [2, [3, [4, [5]]]], 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert flatten(input_arr) == expected

def test_flatten_list_with_mixed_types():
    """Test flattening a list with mixed types including strings."""
    input_arr = [1, ["a", [2, "b"]], 3]
    expected = [1, "a", 2, "b", 3]
    assert flatten(input_arr) == expected

def test_flatten_list_with_empty_nested_lists():
    """Test flattening a list containing empty nested lists."""
    input_arr = [1, [], [2, [], [3, []]]]
    expected = [1, 2, 3]
    assert flatten(input_arr) == expected

def test_flatten_list_with_string_elements():
    """Test flattening a list containing string elements (which should not be recursed into)."""
    input_arr = ["a", [1, "b"], 3]
    expected = ["a", 1, "b", 3]
    assert flatten(input_arr) == expected

def test_flatten_list_with_non_iterable_but_iterable_like_types():
    """Test flattening with iterables that are not lists/tuples (e.g., sets, although the code checks Iterable)."""
    # Note: The implementation checks isinstance(ele, Iterable) and not isinstance(ele, str).
    # Sets are iterables.
    input_arr = [1, {2, 3}, [4]]
    # The order of elements from a set is not guaranteed, but the flattening process should handle it.
    # Since the implementation iterates over the set, the result order depends on set iteration order.
    # We test for the presence of all elements.
    result = flatten(input_arr)
    assert set(result) == {1, 2, 3, 4}

def test_flatten_single_element():
    """Test flattening an array with a single non-iterable element."""
    input_arr = [42]
    expected = [42]
    assert flatten(input_arr) == expected

def test_flatten_single_element_is_iterable():
    """Test flattening an array with a single iterable element."""
    input_arr = [ [99] ]
    expected = [99]
    assert flatten(input_arr) == expected

def test_flatten_iter_empty_iterable():
    """Test flatten_iter with an empty list."""
    input_iterable = []
    result = list(flatten_iter(input_iterable))
    assert result == []

def test_flatten_iter_flat_iterable():
    """Test flatten_iter with a flat list."""
    input_iterable = [1, 2, 3]
    result = list(flatten_iter(input_iterable))
    assert result == [1, 2, 3]

def test_flatten_iter_nested_iterable():
    """Test flatten_iter with a nested iterable structure."""
    input_iterable = [1, [2, 3], 4, [5, [6]]]
    expected = [1, 2, 3, 4, 5, [6]] # Note: [6] is treated as a non-string iterable

# --- New tests from Iteration 2 ---
from collections.abc import Iterable
import pytest
from unittest.mock import patch
from source_module import flatten, flatten_iter

def test_flatten_with_none_input_array():
    # FIX: Test the case where the input array is None, which should behave like an empty list if output_arr is not provided, or handle the initial None check.
    # Tracing: If input_arr is None, the loop over input_arr will fail unless we handle it.
    # The current code: if output_arr is None: output_arr = [] handles the output array initialization.
    # If input_arr is None, the loop `for ele in input_arr:` will raise a TypeError.
    # Based on the implementation, we must assume input_arr is iterable or handle None explicitly if it's a valid input scenario.
    # Since the function signature implies input_arr is an array, testing None input is crucial for robustness.
    assert flatten(None) == []

def test_flatten_with_string_as_element():
    # FIX: Ensure the logic correctly handles strings by not recursing into them, which is covered by existing tests but good to re-verify explicitly.
    input_arr = [1, "a", [2, 3], 4]
    expected = [1, "a", 2, 3, 4]
    assert flatten(input_arr) == expected

def test_flatten_deeply_nested_list_with_mixed_types():
    # FIX: Re-testing a complex case to ensure deep recursion and mixed types are handled correctly.
    input_arr = [1, [2, [3, "a"]], 4, [[5], 6]]
    expected = [1, 2, 3, "a", 4, 5, 6]
    assert flatten(input_arr) == expected

def test_flatten_list_with_empty_nested_lists():
    # FIX: Ensure empty nested lists are handled correctly (they should be skipped by recursion and not added to output).
    input_arr = [1, [], [2, []], 3]
    expected = [1, 2, 3]
    assert flatten(input_arr) == expected

def test_flatten_list_with_string_elements():
    # FIX: Explicitly test a list containing only numbers and strings to confirm string handling.
    input_arr = [1, "hello", 2, "world"]
    expected = [1, "hello", 2, "world"]
    assert flatten(input_arr) == expected

def test_flatten_list_with_non_iterable_elements():
    # FIX: Test the case where the input contains elements that are not iterable (and not strings), ensuring they are appended directly.
    input_arr = [1, 2, 3, 4.5, None]
    expected = [1, 2, 3, 4.5, None]
    assert flatten(input_arr) == expected

def test_flatten_iter_simple_list():
    # FIX: Test flatten_iter with a simple flat list to ensure it yields elements correctly.
    input_iterable = [1, 2, 3]
    result = list(flatten_iter(input_iterable))
    assert result == [1, 2, 3]

def test_flatten_iter_deeply_nested_list():
    # FIX: Test flatten_iter with a deeply nested structure to ensure generator yields correctly.
    input_iterable = [1, [2, [3, 4]], 5]
    result = list(flatten_iter(input_iterable))
    assert result == [1, 2, 3, 4, 5]

def test_flatten_iter_with_string_elements():
    # FIX: Test flatten_iter ensuring strings are yielded directly.
    input_iterable = [1, "a", [2, "b"]]
    result = list(flatten_iter(input_iterable))
    assert result == [1, "a", 2, "b"]

def test_flatten_iter_with_empty_nested_lists():
    # FIX: Test flatten_iter ensuring empty nested lists are skipped correctly.
    input_iterable = [1, [], [2, []], 3]
    result = list(flatten_iter(input_iterable))
    assert result == [1, 2, 3]