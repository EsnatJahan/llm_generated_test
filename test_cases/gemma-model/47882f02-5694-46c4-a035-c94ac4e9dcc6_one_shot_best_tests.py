import pytest
from source_module import sumset

def test_sumset_basic_case():
    """Tests the sumset calculation for two standard sets."""
    set_a = {1, 2, 3}
    set_b = {4, 5, 6}
    expected_result = {5, 6, 7, 8, 9}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_larger_set_b():
    """Tests the sumset calculation when the second set has more elements."""
    set_a = {1, 2, 3}
    set_b = {4, 5, 6, 7}
    expected_result = {5, 6, 7, 8, 9, 10}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_disjoint_sets():
    """Tests the sumset calculation when sets have no overlapping elements."""
    set_a = {10, 20}
    set_b = {1, 2}
    expected_result = {11, 12, 21, 22}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_overlapping_elements():
    """Tests the sumset calculation when sets have overlapping elements."""
    set_a = {1, 2}
    set_b = {2, 3}
    # Expected: (1+2), (1+3), (2+2), (2+3) -> {3, 4, 4, 5} -> {3, 4, 5}
    expected_result = {3, 4, 5}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_empty_set_a():
    """Tests the sumset calculation when the first set is empty."""
    set_a = set()
    set_b = {1, 2, 3}
    expected_result = set()
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_empty_set_b():
    """Tests the sumset calculation when the second set is empty."""
    set_a = {1, 2, 3}
    set_b = set()
    expected_result = set()
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_empty_sets():
    """Tests the sumset calculation when both sets are empty."""
    set_a = set()
    set_b = set()
    expected_result = set()
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_negative_numbers():
    """Tests the sumset calculation involving negative numbers."""
    set_a = {-1, 1}
    set_b = {2, -2}
    # Expected: (-1+2)=1, (-1-2)=-3, (1+2)=3, (1-2)=-1
    expected_result = {-3, -1, 1, 3}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_with_zero():
    """Tests the sumset calculation involving zero."""
    set_a = {0, 5}
    set_b = {1, 2}
    # Expected: (0+1)=1, (0+2)=2, (5+1)=6, (5+2)=7
    expected_result = {1, 2, 6, 7}
    assert sumset(set_a, set_b) == expected_result

def test_sumset_type_checking_set_a_not_set():
    """Tests that an AssertionError is raised if set_a is not a set."""
    with pytest.raises(AssertionError) as excinfo:
        sumset([1, 2], {3})
    assert "The input value of [set_a=[1, 2]] is not a set" in str(excinfo.value)