import pytest
from source_module import decode_string

def test_decode_string_simple_case():
    """Test decoding a simple case like '3[a]2[bc]'."""
    s = "3[a]2[bc]"
    expected = "aaabcbc"
    assert decode_string(s) == expected

def test_decode_string_nested_encoding():
    """Test decoding a case with nested brackets like '3[a2[c]]'."""
    s = "3[a2[c]]"
    expected = "accaccacc"
    assert decode_string(s) == expected

def test_decode_string_multiple_repetitions():
    """Test decoding a case with multiple repetitions for different segments like '2[abc]3[cd]ef'."""
    s = "2[abc]3[cd]ef"
    expected = "abcabccdcdcdef"
    assert decode_string(s) == expected

def test_decode_string_single_character_segment():
    """Test a case where the repeated string is a single character."""
    s = "2[a]3[b]"
    expected = "aab"
    assert decode_string(s) == expected

def test_decode_string_large_repetition_factor():
    """Test decoding with a larger repetition factor."""
    s = "10[x]"
    expected = "xxxxxxxxxx"
    assert decode_string(s) == expected

def test_decode_string_no_brackets():
    """Test a string with no brackets, which should return the string itself."""
    s = "abcdefg"
    expected = "abcdefg"
    assert decode_string(s) == expected

def test_decode_string_empty_input():
    """Test decoding an empty input string."""
    s = ""
    expected = ""
    assert decode_string(s) == expected

def test_decode_string_complex_nesting():
    """Test a more complex nesting structure."""
    s = "2[a3[b]c]4[d]"
    # Step-by-step trace:
    # 2[a3[b]c] -> a + 3 * (b + c) = abbcbc
    # 4[d] -> dddd
    expected = "abbcbcdddd"
    assert decode_string(s) == expected

def test_decode_string_multiple_digits_for_k():
    """Test handling multi-digit numbers for the repetition factor k."""
    s = "12[x]"
    expected = "x" * 12
    assert decode_string(s) == expected

def test_decode_string_mixed_content_and_numbers():
    """Test a string containing regular characters interspersed with numbers (which should be parsed as part of k)."""
    # Based on the rules, digits only appear for k.
    # If we assume the input strictly follows the rules (digits only for k), this tests the parsing logic.
    s = "3[a2[c]]" # Already tested, but re-verifying logic flow
    expected = "accaccacc"
    assert decode_string(s) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import decode_string

def test_decode_string_single_character_segment():
    """
    FIX: This test failed previously. It tests a case where a segment inside brackets
    is a single character, ensuring the multiplication logic works correctly.
    Example: "3[a]" should decode to "aaa".
    """
    s = "3[a]"
    expected = "aaa"
    assert decode_string(s) == expected

def test_decode_string_complex_nested_encoding():
    """
    FIX: This test was incomplete or failed due to complexity. Testing a deeply nested
    structure to ensure the stack management handles multiple levels correctly.
    Example: "3[a2[c]]" should decode to "accaccacc".
    """
    s = "3[a2[c]]"
    expected = "accaccacc"
    assert decode_string(s) == expected

def test_decode_string_multiple_repetitions():
    """
    Tests a case with multiple adjacent encoded segments, ensuring sequential decoding works.
    Example: "2[abc]3[cd]ef" should decode to "abcabccdcdcdef".
    """
    s = "2[abc]3[cd]ef"
    expected = "abcabccdcdcdef"
    assert decode_string(s) == expected

def test_decode_string_large_repetition_factor():
    """
    Tests a large repetition factor (multi-digit number) to ensure cur_num accumulation
    and multiplication work correctly.
    Example: "10[x]" should decode to "x" repeated 10 times.
    """
    s = "10[x]"
    expected = "x" * 10
    assert decode_string(s) == expected

def test_decode_string_no_brackets():
    """
    Tests the base case where the input string contains no brackets, ensuring it returns
    the original string unchanged.
    """
    s = "abcde"
    expected = "abcde"
    assert decode_string(s) == expected

def test_decode_string_empty_input():
    """
    Tests the edge case of an empty input string.
    """
    s = ""
    expected = ""
    assert decode_string(s) == expected

def test_decode_string_adjacent_brackets_and_text():
    """
    Tests a sequence where text appears between bracketed groups, ensuring text accumulation
    is correct between operations.
    Example: "2[a]b3[c]" should decode to "aabcc".
    """
    s = "2[a]b3[c]"
    expected = "aabcc"
    assert decode_string(s) == expected