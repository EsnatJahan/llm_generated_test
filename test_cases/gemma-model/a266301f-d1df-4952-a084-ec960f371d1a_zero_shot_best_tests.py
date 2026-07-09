import pytest
from source_module import is_isomorphic

def test_isomorphic_example_1():
    """Test case based on Example 1: s = "egg", t = "add" should return True."""
    assert is_isomorphic("egg", "add") is True

def test_isomorphic_example_2():
    """Test case based on Example 2: s = "foo", t = "bar" should return False."""
    assert is_isomorphic("foo", "bar") is False

def test_isomorphic_example_3():
    """Test case based on Example 3: s = "paper", t = "title" should return True."""
    assert is_isomorphic("paper", "title") is True

def test_isomorphic_identical_strings():
    """Test case where strings are identical should return True (a character maps to itself)."""
    assert is_isomorphic("abc", "abc") is True

def test_isomorphic_empty_strings():
    """Test case for empty strings should return True."""
    assert is_isomorphic("", "") is True

def test_isomorphic_different_lengths():
    """Test case where lengths are different should return False."""
    assert is_isomorphic("a", "ab") is False
    assert is_isomorphic("abc", "ab") is False
    assert is_isomorphic("", "a") is False

def test_isomorphic_one_char_mapping():
    """Test case where one character maps to itself and others map uniquely."""
    # s="aba", t="xyx" -> a->x, b->y. Valid.
    assert is_isomorphic("aba", "xyx") is True

def test_isomorphic_failure_duplicate_target():
    """Test case where two different source characters map to the same target character (violates rule: No two characters may map to the same character)."""
    # s="foo", t="bar" (already tested, but re-verifying logic path)
    # s="aba", t="xyy" -> a->x, b->y, a->y. Fails because 'a' already maps to 'x', but here 'a' tries to map to 'y'.
    assert is_isomorphic("aba", "xyy") is False

def test_isomorphic_failure_inconsistent_mapping():
    """Test case where a character maps to different characters across occurrences (violates rule: All occurrences of a character must be replaced with another character while preserving the order of characters)."""
    # s="aba", t="xyx" (Valid)
    # s="aba", t="xyy" (Fails because first 'a' maps to 'x', second 'a' must also map to 'x', but t[2] is 'y')
    assert is_isomorphic("aba", "xyy") is False

def test_isomorphic_complex_case():
    """Test a more complex isomorphic case."""
    # s="paper", t="title" (Already tested, but good to confirm logic path)
    assert is_isomorphic("paper", "title") is True

def test_isomorphic_failure_self_mapping_conflict():
    """Test case where a character maps to itself, but another character tries to map to that same self-mapped character."""
    # s="aba", t="aaa" -> a->a, b->a. Fails because 'b' tries to map to 'a', but 'a' already maps to 'a'.
    assert is_isomorphic("aba", "aaa") is False