import bisect
import pytest
from source_module import next_greatest_letter, next_greatest_letter_v1, next_greatest_letter_v2

def test_next_greatest_letter_example_1():
    """Test case based on the first example provided in the docstring."""
    letters = ["c", "f", "j"]
    target = "a"
    expected = "c"
    assert next_greatest_letter(letters, target) == expected
    assert next_greatest_letter_v1(letters, target) == expected
    assert next_greatest_letter_v2(letters, target) == expected

def test_next_greatest_letter_example_2():
    """Test case where target is equal to an existing letter."""
    letters = ["c", "f", "j"]
    target = "c"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected
    assert next_greatest_letter_v1(letters, target) == expected
    assert next_greatest_letter_v2(letters, target) == expected

def test_next_greatest_letter_example_3():
    """Test case where target is between two letters."""
    letters = ["c", "f", "j"]
    target = "d"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected
    assert next_greatest_letter_v1(letters, target) == expected
    assert next_greatest_letter_v2(letters, target) == expected

def test_next_greatest_letter_target_smaller_than_all():
    """Test case where target is smaller than the smallest letter."""
    letters = ["c", "f", "j"]
    target = "z"  # Assuming 'z' is lexicographically larger than 'j' for wrap-around logic, but testing based on input constraints.
    # Based on the wrap-around rule: if target='z' and letters=['a', 'b'], answer is 'a'.
    # Here, we test target smaller than the minimum element 'c'.
    target_small = "b"
    expected = "c"
    assert next_greatest_letter(letters, target_small) == expected
    assert next_greatest_letter_v1(letters, target_small) == expected
    assert next_greatest_letter_v2(letters, target_small) == expected

def test_next_greatest_letter_target_larger_than_all():
    """Test case where target is larger than the largest letter (testing wrap-around)."""
    letters = ["c", "f", "j"]
    target = "z"  # Assuming 'z' is outside the range of letters, testing wrap-around logic.
    # If target is 'j', the next greater should wrap to 'c'.
    target_j = "j"
    expected_wrap = "c"
    assert next_greatest_letter(letters, target_j) == expected_wrap
    assert next_greatest_letter_v1(letters, target_j) == expected_wrap
    assert next_greatest_letter_v2(letters, target_j) == expected_wrap

def test_next_greatest_letter_boundary_case_first_element():
    """Test case where the smallest element is the answer (target is smaller than the first element)."""
    letters = ["a", "c", "f"]
    target = "z" # A value guaranteed to be larger than all letters in standard ASCII, testing wrap-around logic.
    # If target is 'z', it should wrap to 'a'.
    expected = "a"
    assert next_greatest_letter(letters, target) == expected
    assert next_greatest_letter_v1(letters, target) == expected
    assert next_greatest_letter_v2(letters, target) == expected

def test_next_greatest_letter_boundary_case_last_element():
    """Test case where the last element is the answer (target is just before the last element)."""
    letters = ["a", "c", "f"]
    target = "e"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected
    assert next_greatest_letter_v1(letters, target) == expected