import pytest
from source_module import find_difference

def test_find_difference_example_case():
    """
    Tests the example case provided in the docstring: s = "abcd", t = "abecd".
    The added character should be 'e'.
    """
    s = "abcd"
    t = "abecd"
    expected_difference = 'e'
    assert find_difference(s, t) == expected_difference

def test_find_difference_simple_case():
    """
    Tests a simple case where the added character is at the end.
    s = "abc", t = "abca". Added character is 'a'.
    """
    s = "abc"
    t = "abca"
    # s + t = "abcabca"
    # XOR calculation: ord('a') ^ ord('b') ^ ord('c') ^ ord('a') ^ ord('b') ^ ord('c') ^ ord('a')
    # (ord('a') ^ ord('a')) ^ (ord('b') ^ ord('b')) ^ (ord('c') ^ ord('c')) ^ ord('a')
    # = 0 ^ 0 ^ 0 ^ ord('a') = ord('a')
    expected_difference = 'a'
    assert find_difference(s, t) == expected_difference

def test_find_difference_added_character_in_middle():
    """
    Tests a case where the added character is in the middle of the shuffled string.
    s = "abc", t = "acbe". Added character is 'e'.
    """
    s = "abc"
    t = "acbe"
    # s + t = "abcacbe"
    # XOR calculation: ord('a') ^ ord('b') ^ ord('c') ^ ord('a') ^ ord('c') ^ ord('b') ^ ord('e')
    # = (ord('a')^ord('a')) ^ (ord('b')^ord('b')) ^ (ord('c')^ord('c')) ^ ord('e')
    # = 0 ^ 0 ^ 0 ^ ord('e') = ord('e')
    expected_difference = 'e'
    assert find_difference(s, t) == expected_difference

def test_find_difference_s_is_empty():
    """
    Tests the edge case where s is an empty string.
    s = "", t = "abc". The added character should be one of 'a', 'b', or 'c'.
    If s="", s+t = t. The result should be the character that appears an odd number of times in t.
    Since t is s shuffled + 1 char, if s="", t has length 1.
    Let s="", t="x". s+t="x". result = chr(ord('x')).
    """
    s = ""
    t = "x"
    expected_difference = 'x'
    assert find_difference(s, t) == expected_difference

def test_find_difference_s_with_duplicates():
    """
    Tests a case where s contains duplicate characters.
    s = "aab", t = "aabc". Added character is 'c'.
    """
    s = "aab"
    t = "aabc"
    # s + t = "aabaabc"
    # Counts: a: 4, b: 2, c: 1
    # XOR sum will be ord('c')
    expected_difference = 'c'
    assert find_difference(s, t) == expected_difference

def test_find_difference_s_and_t_are_identical_except_for_one_char():
    """
    Tests a case where s and t are very similar, ensuring the XOR logic works correctly.
    s = "abc", t = "acb". (This violates the problem premise that t is s shuffled + 1 char,
    but tests the core XOR property if we treat s+t as the combined set).
    If s="abc", t="acb", s+t="abcacb".
    a: 2, b: 2, c: 2. XOR sum should be chr(0) which is '\x00'.
    """
    s = "abc"
    t = "acb"
    # s + t = "abcacb"
    # ord('a')^ord('b')^ord('c') ^ ord('a')^ord('c