import pytest
from source_module import sumset

def test_sumset_basic_case():
    """
    Tests the sumset calculation with two standard sets, matching the first doctest example.
    """
    set_a = {1, 2, 3}
    set_b = {4, 5, 6}
    expected_result = {5, 6, 7, 8, 9}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_larger_set_b():
    """
    Tests the sumset calculation when the second set (set_b) has more elements,
    matching the second doctest example.
    """
    set_a = {1, 2, 3}
    set_b = {4, 5, 6, 7}
    expected_result = {5, 6, 7, 8, 9, 10}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_disjoint_sets():
    """
    Tests the sumset calculation where the sets have no overlapping elements.
    """
    set_a = {10, 20}
    set_b = {1, 2}
    expected_result = {11, 12, 21, 22}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_overlapping_elements():
    """
    Tests the sumset calculation where the sets share elements,
    ensuring the resulting set correctly handles duplicates from the Cartesian product.
    """
    set_a = {1, 2}
    set_b = {2, 3}
    # Products: (1+2)=3, (1+3)=4, (2+2)=4, (2+3)=5
    expected_result = {3, 4, 5}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_empty_set_a():
    """
    Tests the sumset calculation when the first set (set_a) is empty.
    The result should be an empty set.
    """
    set_a = set()
    set_b = {1, 2, 3}
    expected_result = set()
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_empty_set_b():
    """
    Tests the sumset calculation when the second set (set_b) is empty.
    The result should be an empty set.
    """
    set_a = {1, 2, 3}
    set_b = set()
    expected_result = set()
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_empty_sets():
    """
    Tests the sumset calculation when both sets are empty.
    The result should be an empty set.
    """
    set_a = set()
    set_b = set()
    expected_result = set()
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_negative_numbers():
    """
    Tests the sumset calculation involving negative numbers.
    """
    set_a = {-1, 1}
    set_b = {2, 3}
    # Products: (-1+2)=1, (-1+3)=2, (1+2)=3, (1+3)=4
    expected_result = {1, 2, 3, 4}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_zero():
    """
    Tests the sumset calculation involving zero.
    """
    set_a = {0, 5}
    set_b = {2, 3}
    # Products: (0+2)=2, (0+3)=3, (5+2)=7, (5+3)=8
    expected_result = {2, 3, 7, 8}
    assert sumset(set_a, set_b) == expected_result