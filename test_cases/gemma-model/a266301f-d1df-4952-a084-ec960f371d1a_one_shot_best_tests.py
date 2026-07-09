import pytest
from source_module import is_isomorphic

def test_is_isomorphic_example_1():
    """Test case based on Example 1: s = "egg", t = "add" should be True."""
    assert is_isomorphic("egg", "add") is True

def test_is_isomorphic_example_2():
    """Test case based on Example 2: s = "foo", t = "bar" should be False."""
    assert is_isomorphic("foo", "bar") is False

def test_is_isomorphic_example_3():
    """Test case based on Example 3: s = "paper", t = "title" should be True."""
    assert is_isomorphic("paper", "title") is True

def test_is_isomorphic_identical_strings():
    """Test case where strings are identical, which should be isomorphic."""
    assert is_isomorphic("abc", "abc") is True

def test_is_isomorphic_one_char_maps_to_itself():
    """Test case where a character maps to itself, e.g., s="aba", t="aba"."""
    assert is_isomorphic("aba", "aba") is True

def test_is_isomorphic_different_chars_map_correctly():
    """Test case where different characters map correctly, e.g., s="ab", t="cd"."""
    assert is_isomorphic("ab", "cd") is True

def test_is_isomorphic_one_to_many_mapping_failure():
    """Test case where one character in s maps to two different characters in t (violates rule: No two characters may map to the same character)."""
    # s[0]='a' -> t[0]='x'
    # s[1]='a' -> t[1]='y' (This should fail because 'a' already maps to 'x')
    assert is_isomorphic("aa", "xy") is False

def test_is_isomorphic_many_to_one_mapping_failure():
    """Test case where two different characters in s map to the same character in t (violates rule: No two characters may map to the same character)."""
    # s[0]='a' -> t[0]='x'
    # s[1]='b' -> t[1]='x' (This should fail because 'a' maps to 'x', and now 'b' tries to map to 'x')
    assert is_isomorphic("ab", "xx") is False

def test_is_isomorphic_different_lengths():
    """Test case where string lengths are different, which should immediately return False."""
    assert is_isomorphic("abc", "abcd") is False
    assert is_isomorphic("abc", "ab") is False
    assert is_isomorphic("", "") is True # Edge case: empty strings are isomorphic

def test_is_isomorphic_empty_strings():
    """Test case for two empty strings."""
    assert is_isomorphic("", "") is True

def test_is_isomorphic_complex_case():
    """Test a more complex case to ensure dictionary logic holds."""
    # s = "paper", t = "title" (p->t, a->i, e->l, r->e)
    assert is_isomorphic("paper", "title") is True

def test_is_isomorphic_failure_at_end():
    """Test a case where the failure occurs towards the end of the string."""
    # s = "aba", t = "xyx" (a->x, b->y, a->x. This is valid)
    assert is_isomorphic("aba", "xyx") is True
    
    # s = "aba", t = "xyy" (a->x, b->y, a->y. This fails because 'a' maps to 'x' but then tries to map to 'y')
    assert is_isomorphic("aba", "xyy") is False