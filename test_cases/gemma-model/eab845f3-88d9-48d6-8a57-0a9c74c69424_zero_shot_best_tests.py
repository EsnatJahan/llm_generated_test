import pytest
from source_module import recursive, iterative, pythonic, ultra_pythonic

def test_recursive_empty_string():
    """Test recursive function with an empty string."""
    assert recursive("") == ""

def test_recursive_single_character():
    """Test recursive function with a single character string."""
    assert recursive("a") == "a"

def test_recursive_simple_even_length():
    """Test recursive function with a simple even-length string."""
    # s = "abcd" -> recursive("cd") + recursive("ab")
    # recursive("cd") -> recursive("d") + recursive("c") = "d" + "c" = "dc"
    # recursive("ab") -> recursive("b") + recursive("a") = "b" + "a" = "ba"
    # Result: "dcba"
    assert recursive("abcd") == "dcba"

def test_recursive_simple_odd_length():
    """Test recursive function with a simple odd-length string."""
    # s = "abc" -> recursive("c") + recursive("ab")
    # recursive("c") = "c"
    # recursive("ab") = "ba"
    # Result: "cba"
    assert recursive("abc") == "cba"

def test_recursive_longer_string():
    """Test recursive function with a longer string to check recursion depth."""
    # s = "abcdef" (l=6, l//2=3) -> recursive("def") + recursive("abc")
    # recursive("def") -> recursive("f") + recursive("de")
    #   recursive("f") = "f"
    #   recursive("de") -> recursive("e") + recursive("d") = "ed"
    #   recursive("def") = "f" + "ed" = "fed"
    # recursive("abc") -> recursive("c") + recursive("ab")
    #   recursive("c") = "c"
    #   recursive("ab") = "ba"
    #   recursive("abc") = "c" + "ba" = "cba"
    # Result: "fed" + "cba" = "fedcba"
    assert recursive("abcdef") == "fedcba"

def test_iterative_empty_string():
    """Test iterative function with an empty string."""
    assert iterative("") == ""

def test_iterative_single_character():
    """Test iterative function with a single character string."""
    assert iterative("a") == "a"

def test_iterative_simple_even_length():
    """Test iterative function with a simple even-length string."""
    # s = "abcd" -> reverse to "dcba"
    assert iterative("abcd") == "dcba"

def test_iterative_simple_odd_length():
    """Test iterative function with a simple odd-length string."""
    # s = "abc" -> reverse to "cba"
    assert iterative("abc") == "cba"

def test_iterative_palindrome():
    """Test iterative function with a palindrome string."""
    # s = "aba" -> reverse to "aba"
    assert iterative("aba") == "aba"

def test_iterative_mixed_characters():
    """Test iterative function with mixed characters."""
    # s = "hello" -> reverse to "olleh"
    assert iterative("hello") == "olleh"

def test_pythonic_string_reversal():
    """Test pythonic function which reverses the string using reversed() and join."""
    # s = "abc" -> reversed is ['c', 'b', 'a'] -> "cba"
    assert pythonic("abc") == "cba"

def test_pythonic_empty_string():
    """Test pythonic function with an empty string."""
    assert pythonic("") == ""

def test_pythonic_palindrome():
    """Test pythonic function with a palindrome string."""
    # s = "aba" -> reversed is ['a', 'b', 'a'] -> "aba"
    assert pythonic("aba") == "aba"

def test_ultra_pythonic_string_reversal():
    """Test ultra_pythonic function which reverses the string using slicing [::-1]."""
    # s = "abc" -> s[::-1] is "cba"
    assert ultra_pythonic("abc") == "cba"