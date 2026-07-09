import pytest
from source_module import next_greatest_letter, next_greatest_letter_v1, next_greatest_letter_v2

def test_next_greatest_letter_example_1():
    """Tests next_greatest_letter with the first example provided in the docstring."""
    letters = ["c", "f", "j"]
    target = "a"
    expected = "c"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_example_2():
    """Tests next_greatest_letter with the second example provided in the docstring."""
    letters = ["c", "f", "j"]
    target = "c"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_example_3():
    """Tests next_greatest_letter with the third example provided in the docstring."""
    letters = ["c", "f", "j"]
    target = "d"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_wrap_around():
    """Tests next_greatest_letter when wrap-around is required (target='z')."""
    # Assuming 'a' through 'z' are the letters, but using lowercase letters as per problem context.
    # Let's test a wrap-around scenario based on the logic: target='z', letters=['a', 'b'] -> expected 'a'
    letters = ["a", "b"]
    target = "z"
    # bisect.bisect(["a", "b"], "z") returns 2. 2 % 2 = 0. letters[0] is "a".
    expected = "a"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_target_smaller_than_all():
    """Tests next_greatest_letter when target is smaller than all elements."""
    letters = ["c", "f", "j"]
    target = "a"
    expected = "c"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_target_between_elements():
    """Tests next_greatest_letter when target falls between two elements."""
    letters = ["c", "f", "j"]
    target = "e"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_target_equal_to_element():
    """Tests next_greatest_letter when target is equal to an element."""
    letters = ["c", "f", "j"]
    target = "c"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_target_larger_than_all():
    """Tests next_greatest_letter when target is larger than all elements (should wrap around to the first element)."""
    letters = ["a", "b"]
    target = "z"
    # bisect.bisect(["a", "b"], "z") returns 2. 2 % 2 = 0. letters[0] is "a".
    expected = "a"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_single_element():
    """Tests next_greatest_letter with a list containing only one element."""
    letters = ["m"]
    target = "l"
    expected = "m"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_v1_normal_case():
    """Tests next_greatest_letter_v1 with a standard case."""
    letters = ["c", "f", "j"]
    target = "a"
    expected = "c"
    assert next_greatest_letter_v1(letters, target) == expected

def test_next_greatest_letter_v1_target_smaller_than_first():
    """Tests next_greatest_letter_v1 when target is smaller than the first element."""
    letters = ["c", "f", "j"]
    target = "a"

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import next_greatest_letter, next_greatest_letter_v1, next_greatest_letter_v2

def test_next_greatest_letter_example_1():
    """Test case based on doctest: letters = ["c", "f", "j"], target = "a", Output: "c"."""
    letters = ["c", "f", "j"]
    target = "a"
    expected = "c"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_example_2():
    """Test case based on doctest: letters = ["c", "f", "j"], target = "c", Output: "f"."""
    letters = ["c", "f", "j"]
    target = "c"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_example_3():
    """Test case based on doctest: letters = ["c", "f", "j"], target = "d", Output: "f"."""
    letters = ["c", "f", "j"]
    target = "d"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_wrap_around():
    """Test case for wrap-around scenario: target = 'z', letters = ['a', 'b'], answer should be 'a'."""
    letters = ["a", "b"]
    target = "z"
    # bisect('a', 'z') returns 2. 2 % 2 = 0. letters[0] is 'a'.
    expected = "a"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_target_smaller_than_all():
    """Test case where target is smaller than all letters, testing wrap-around logic."""
    letters = ["c", "f", "j"]
    target = "a"
    expected = "c"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_target_between_elements():
    """Test case where target falls between two elements."""
    letters = ["c", "f", "j"]
    target = "d"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

def test_next_greatest_letter_target_equal_to_element():
    """Test case where target is equal to an element, expecting the next element."""
    letters = ["c", "f", "j"]
    target = "c"
    expected = "f"
    assert next_greatest_letter(letters, target) == expected

# --- Tests for next_greatest_letter_v1 (Binary Search) ---

def test_next_greatest_letter_v1_target_smaller_than_first():
    """Test case for v1: target smaller than the first element (should return first element)."""
    letters = ["c", "f", "j"]
    target = "a"
    expected = "c"
    assert next_greatest_letter_v1(letters, target) == expected

def test_next_greatest_letter_v1_target_equal_to_first():
    """Test case for v1: target equal to the first element (should return the next element)."""
    letters = ["c", "f", "j"]
    target = "c"
    expected = "f"
    assert next_greatest_letter_v1(letters, target) == expected

def test_next_greatest_letter_v1_target_between_elements():
    """Test case for v1: target between elements."""
    letters = ["c", "f", "j"]
    target = "d"
    expected = "f"
    assert next_greatest_letter_v1(letters, target) == expected

def test_next_greatest_letter_v1_target_equal_to_last():
    """Test case for v1: target equal to the last element (should wrap around to the first element)."""
    letters = ["c", "f", "j"]
    target = "j"
    # The logic should find left=3, which is