import pytest
from source_module import find_difference

def test_find_difference_example_case():
    """Tests the function with the example provided in the docstring."""
    s = "abcd"
    t = "abecd"
    # s + t = "abcdabecd"
    # XOR calculation: ord('a') ^ ord('b') ^ ord('c') ^ ord('d') ^ ord('a') ^ ord('b') ^ ord('e') ^ ord('c') ^ ord('d')
    # Since each character in s appears twice in s+t, they cancel out (x ^ x = 0).
    # The remaining characters are the added character 'e'.
    expected = 'e'
    assert find_difference(s, t) == expected

def test_find_difference_simple_case():
    """Tests a simple case where one character is added."""
    s = "abc"
    t = "acb"  # 'b' is shuffled, 'c' is added at the end (or vice versa, the logic handles it)
    # s + t = "abcacb"
    # ord('a') ^ ord('b') ^ ord('c') ^ ord('a') ^ ord('c') ^ ord('b')
    # Pairs cancel out: (a^a) ^ (b^b) ^ (c^c) = 0
    # Wait, the logic is: XOR of all characters in s + t.
    # s = "abc", t = "acb". s+t = "abcacb"
    # ord('a') ^ ord('b') ^ ord('c') ^ ord('a') ^ ord('c') ^ ord('b') = 0
    # This test case is flawed if we assume the logic always finds the added character.
    # Let's re-examine the property: s is a shuffle of t minus one char.
    # If s="abc", t="acb", then t is a shuffle of s + 'x' where x is one of {a, b, c}.
    # If s="abc", t="acb", the added character must be 'b' if s="ac" and t="acb" (not the case here).
    # Let's use the example structure: s="abcd", t="abecd". s is a subset of t.
    
    # Test case where 'd' is added to 'abc' -> s="abc", t="abcd"
    s_simple = "abc"
    t_simple = "abcd"
    # s + t = "abcabcd"
    # ord('a')^ord('b')^ord('c') ^ ord('a')^ord('b')^ord('c') ^ ord('d')
    # (a^a) ^ (b^b) ^ (c^c) ^ ord('d') = ord('d')
    expected = 'd'
    assert find_difference(s_simple, t_simple) == expected

def test_find_difference_added_at_start():
    """Tests a case where the added character is at the beginning of t."""
    s = "bc"
    t = "abc"  # 'a' is added at the start
    # s + t = "bcabc"
    # ord('b') ^ ord('c') ^ ord('a') ^ ord('b') ^ ord('c')
    # (b^b) ^ (c^c) ^ ord('a') = ord('a')
    expected = 'a'
    assert find_difference(s, t) == expected

def test_find_difference_added_at_end():
    """Tests a case where the added character is at the end of t."""
    s = "ab"
    t = "aba"  # 'a' is added at the end
    # s + t = "ababa"
    # ord('a') ^ ord('b') ^ ord('a') ^ ord('b') ^ ord('a')
    # (a^a) ^ (b^b) ^ (a^a) = 0. This is incorrect based on the logic.
    # Let's trace: s="ab", t="aba". s is a shuffle of t minus one char.
    # If the added char is 'a', then s must be a shuffle of "ab".
    # s+t = "ababa"
    # ord('a') ^ ord('b') ^ ord('a') ^ ord('b') ^ ord('a