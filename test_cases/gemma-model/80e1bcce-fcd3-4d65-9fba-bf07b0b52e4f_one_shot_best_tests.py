from collections.abc import Iterable
import pytest
from source_module import flatten, flatten_iter

def test_flatten_empty_list():
    """Test flattening an empty list."""
    assert flatten([]) == []

def test_flatten_flat_list():
    """Test flattening a list that is already flat."""
    input_arr = [1, 2, 3, 4]
    assert flatten(input_arr) == [1, 2, 3, 4]

def test_flatten_simple_nesting():
    """Test flattening a simple nested list."""
    input_arr = [1, [2, 3], 4, [5, [6]]]
    expected = [1, 2, 3, 4, 5, 6]
    assert flatten(input_arr) == expected

def test_flatten_deep_nesting():
    """Test flattening a deeply nested list."""
    input_arr = [1, [2, [3, [4, 5]]], 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert flatten(input_arr) == expected

def test_flatten_with_strings():
    """Test flattening a list containing strings (strings should not be recursed into)."""
    input_arr = [1, "a", [2, "b"], 3]
    expected = [1, "a", 2, "b", 3]
    assert flatten(input_arr) == expected

def test_flatten_with_empty_nested_lists():
    """Test flattening a list containing empty nested lists."""
    input_arr = [1, [], [2, [], [3]], 4]
    expected = [1, 2, 3, 4]
    assert flatten(input_arr) == expected

def test_flatten_with_mixed_types():
    """Test flattening a list with various data types."""
    input_arr = [1, [2.5, "text", [3]], None, [4, [5.0]]]
    expected = [1, 2.5, "text", 3, None, 4, 5.0]
    assert flatten(input_arr) == expected

def test_flatten_only_nested_list():
    """Test flattening an array composed entirely of nested lists."""
    input_arr = [[1, 2], [3, [4, 5]], 6]
    expected = [1, 2, 3, 4, 5, 6]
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

def test_flatten_iter_simple_nesting():
    """Test flatten_iter with simple nesting."""
    input_iterable = [1, [2, 3], 4]
    result = list(flatten_iter(input_iterable))
    assert result == [1, 2, 3, 4]

def test_flatten_iter_deep_nesting():
    """Test flatten_iter with deep nesting."""
    input_iterable = [1, [2, [3, [4]]], 5]
    result = list(flatten_iter(input_iterable))
    assert result == [1, 2, 3, 4, 5]

def test_flatten_iter_with_strings():
    """Test flatten_iter with strings."""
    input_iterable = [1, "a", [2, "b"], 3]
    result = list(flatten_iter(input_iterable))
    assert result == [1, "a", 2, "b", 3]

def test_flatten_iter_with_empty_nested_lists():
    """Test flatten_iter with empty nested lists."""
    input_iterable = [1, [], [2, [], [3]], 4]
    result = list(flatten_iter(input_iterable))
    assert result == [1, 2, 3, 4]