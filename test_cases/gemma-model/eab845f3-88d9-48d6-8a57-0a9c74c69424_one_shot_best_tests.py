import pytest
from source_module import recursive, iterative, pythonic, ultra_pythonic

def test_recursive_empty_string():
    """Test recursive function with an empty string."""
    assert recursive("") == ""

def test_recursive_single_char():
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
    # s = "abc" -> l=3, l//2=1. recursive("c") + recursive("ab")
    # recursive("c") = "c"
    # recursive("ab") = "ba"
    # Result: "cba"
    assert recursive("abc") == "cba"

def test_recursive_longer_string():
    """Test recursive function with a longer string."""
    # s = "abcdefgh" (l=8, l//2=4) -> recursive("gh") + recursive("abcd")
    # recursive("gh") = "hg"
    # recursive("abcd") = "dcba"
    # Result: "hgdcbacba" (Wait, let's re-trace based on implementation: recursive(s[l//2:]) + recursive(s[:l//2]))
    # s = "abcdefgh"
    # recursive("abcdefgh") = recursive("gh") + recursive("abcd")
    # recursive("gh") (l=2) = recursive("h") + recursive("g") = "h" + "g" = "hg"
    # recursive("abcd") (l=4) = recursive("cd") + recursive("ab")
    #   recursive("cd") (l=2) = "dc"
    #   recursive("ab") (l=2) = "ba"
    #   recursive("abcd") = "dcba"
    # Result: "hg" + "dcba" = "hgdcba"
    assert recursive("abcdefgh") == "hgdcba"

def test_iterative_empty_string():
    """Test iterative function with an empty string."""
    assert iterative("") == ""

def test_iterative_single_char():
    """Test iterative function with a single character string."""
    assert iterative("a") == "a"

def test_iterative_simple_even_length():
    """Test iterative function with a simple even-length string."""
    # s = "abcd" -> reverse is "dcba"
    assert iterative("abcd") == "dcba"

def test_iterative_simple_odd_length():
    """Test iterative function with a simple odd-length string."""
    # s = "abc" -> reverse is "cba"
    assert iterative("abc") == "cba"

def test_iterative_palindrome():
    """Test iterative function with a palindrome string."""
    assert iterative("racecar") == "racecar"

def test_iterative_mixed_case_and_symbols():
    """Test iterative function with mixed characters."""
    assert iterative("aBc123") == "321cBa"

def test_pythonic_string_reversal():
    """Test pythonic function which reverses the string."""
    assert pythonic("hello") == "olleh"

def test_pythonic_empty_string():
    """Test pythonic function with an empty string."""
    assert pythonic("") == ""

def test_pythonic_palindrome():
    """Test pythonic function with a palindrome string."""
    assert pythonic("madam") == "madam"

def test_ultra_pythonic_string_reversal():
    """Test ultra_pythonic function which reverses the string using slicing."""
    assert ultra_pythonic("world") == "dlrow"

def test_ultra_pythonic_empty_string():
    """Test ultra_pythonic function with an empty string."""
    assert ultra_pythonic("") == ""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import recursive, iterative, pythonic, ultra_pythonic

def test_recursive_longer_string_odd_length():
    # FIX: The previous test failed for a longer string, likely due to incorrect recursive splitting logic or base case handling on specific lengths.
    # Tracing recursive(s) splits s into s[l//2:] and s[:l//2].
    # Example: recursive("abcde") -> recursive("de") + recursive("abc")
    # recursive("de") -> recursive("e") + recursive("d") -> "e" + "d" = "ed"
    # recursive("abc") -> recursive("c") + recursive("ab") -> "c" + recursive("a") + recursive("b") -> "c" + "a" + "b" = "cab"
    # Expected: "ed" + "cab" = "edcab"
    s = "abcde"
    expected = "edcab"
    assert recursive(s) == expected

def test_recursive_longer_string_even_length():
    # FIX: Testing a longer even-length string to ensure the recursive splitting handles the midpoint correctly.
    # Example: recursive("abcdef") -> recursive("def") + recursive("abc")
    # recursive("def") -> recursive("f") + recursive("de") -> "f" + recursive("e") + recursive("d") -> "f" + "e" + "d" = "fed"
    # recursive("abc") -> recursive("c") + recursive("ab") -> "c" + recursive("a") + recursive("b") -> "c" + "a" + "b" = "cab"
    # Expected: "fed" + "cab" = "fedcab"
    s = "abcdef"
    expected = "fedcab"
    assert recursive(s) == expected

def test_recursive_edge_case_empty_string():
    # FIX: Although likely covered by existing tests, explicitly testing the empty string ensures the base case (l < 2) is hit correctly.
    s = ""
    expected = ""
    assert recursive(s) == expected

def test_recursive_edge_case_single_char():
    # FIX: Explicitly testing a single character string to ensure the base case (l < 2) returns the string itself.
    s = "a"
    expected = "a"
    assert recursive(s) == expected

def test_iterative_longer_string_even_length():
    # FIX: Testing a longer even-length string to ensure the iterative reversal works correctly.
    # Example: "abcdef" -> "fedcba"
    s = "abcdef"
    expected = "fedcba"
    assert iterative(s) == expected

def test_iterative_longer_string_odd_length():
    # FIX: Testing a longer odd-length string to ensure the iterative reversal works correctly.
    # Example: "abcde" -> "edcba"
    s = "abcde"
    expected = "edcba"
    assert iterative(s) == expected

def test_iterative_edge_case_empty_string():
    # FIX: Explicitly testing the empty string for the iterative function.
    s = ""
    expected = ""
    assert iterative(s) == expected

def test_iterative_edge_case_single_char():
    # FIX: Explicitly testing a single character string for the iterative function.
    s = "z"
    expected = "z"
    assert iterative(s) == expected

def test_pythonic_standard_string():
    # FIX: Testing a standard string to ensure pythonic (reversed and joined) works as expected.
    # "abc" -> reversed is ['c', 'b', 'a'] -> "cba"
    s = "abc"
    expected = "cba"
    assert pythonic(s) == expected

def test_pythonic_empty_string():
    # FIX: Testing the empty string for the pythonic function.
    s = ""
    expected = ""
    assert pythonic(s) == expected

def test_ultra_pythonic_standard_string():
    # FIX: Testing a standard string to ensure ultra_pythonic (s[::-1]) works as expected.
    # "abc" -> "cba"
    s = "abc"
    expected = "cba"
    assert ultra_pythonic(s) == expected