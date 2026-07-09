import pytest
from source_module import encode_rle, decode_rle

def test_encode_rle_empty_input():
    """Test encoding an empty string returns an empty string."""
    assert encode_rle("") == ''

def test_encode_rle_single_character():
    """Test encoding a single character."""
    assert encode_rle("a") == "1a"

def test_encode_rle_all_same_characters():
    """Test encoding a string with all the same characters."""
    assert encode_rle("aaa") == "3a"
    assert encode_rle("bbbbbb") == "6b"

def test_encode_rle_mixed_characters():
    """Test encoding a string with alternating characters."""
    # Input: "abab" -> (1a)(1b)(1a)(1b) -> "1a1b1a1b"
    assert encode_rle("abab") == "1a1b1a1b"

def test_encode_rle_mixed_characters_with_runs():
    """Test encoding a string with runs of characters."""
    # Input: "aaabbcdd" -> (3a)(2b)(1c)(2d) -> "3a2b1c2d"
    assert encode_rle("aaabbcdd") == "3a2b1c2d"

def test_encode_rle_complex_case():
    """Test encoding a complex string with varying run lengths."""
    # Input: "aaabbcdddde" -> (3a)(2b)(1c)(4d)(1e) -> "3a2b1c4d1e"
    assert encode_rle("aaabbcdddde") == "3a2b1c4d1e"

def test_decode_rle_empty_input():
    """Test decoding an empty string returns an empty string."""
    assert decode_rle("") == ''

def test_decode_rle_single_run():
    """Test decoding a string with a single run."""
    # Encoded: "3a" -> Decoded: "aaa"
    assert decode_rle("3a") == "aaa"

def test_decode_rle_multiple_runs():
    """Test decoding a string with multiple runs."""
    # Encoded: "2a1b3c" -> Decoded: "aa" + "b" + "ccc" = "aa bccc"
    assert decode_rle("2a1b3c") == "aabccc"

def test_decode_rle_single_character_run():
    """Test decoding a string where every character is a run of 1."""
    # Encoded: "1a1b1c" -> Decoded: "a" + "b" + "c" = "abc"
    assert decode_rle("1a1b1c") == "abc"

def test_decode_rle_long_runs():
    """Test decoding a string with long runs."""
    # Encoded: "5x2y" -> Decoded: "xxxxx" + "yy" = "xxxxx yy"
    assert decode_rle("5x2y") == "xxxxx yy"

def test_decode_rle_complex_decoding():
    """Test decoding a complex encoded string."""
    # Encoded: "3a2b1c4d1e" -> Decoded: "aaa" + "bb" + "c" + "dddd" + "e" = "aaabbcddde"
    assert decode_rle("3a2b1c4d1e") == "aaabbcddde"

def test_decode_rle_starts_with_count():
    """Test decoding when the encoded string starts with a count."""
    # Encoded: "4z" -> Decoded: "zzzz"
    assert decode_rle("4z") == "zzzz"

def test_decode_rle_consecutive_counts():
    """Test decoding when counts are consecutive digits."""
    # Encoded: "12a3b" -> Decoded: "aa" + "bbb" = "aa bbb"
    assert decode_rle("12a3b") == "aabbb"

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import encode_rle, decode_rle

def test_encode_rle_empty_input():
    """Test encoding an empty string input, which should return an empty string."""
    # FIX: This test seems to pass based on previous output, but it's a fundamental edge case.
    assert encode_rle("") == ''

def test_encode_rle_single_character():
    """Test encoding a single character input."""
    # FIX: Test the base case where input has only one character.
    assert encode_rle("a") == "1a"

def test_encode_rle_all_same_characters():
    """Test encoding a string where all characters are the same."""
    # FIX: Test a long run of the same character.
    assert encode_rle("aaaaa") == "5a"

def test_encode_rle_mixed_characters():
    """Test encoding a string with alternating characters."""
    # FIX: Test a simple alternation pattern.
    assert encode_rle("abab") == "1a1b1a1b"

def test_encode_rle_mixed_characters_with_runs():
    """Test encoding a string with multiple runs of different characters."""
    # FIX: Test a complex scenario involving multiple runs and transitions.
    # Input: aabcccaaa
    # Expected: 2a1b3c3a
    assert encode_rle("aabcccaaa") == "2a1b3c3a"

def test_encode_rle_complex_case():
    """Test a complex sequence involving varying run lengths and transitions."""
    # FIX: Test a more complex sequence to ensure the logic handles transitions correctly.
    # Input: aaabbcdddd
    # Expected: 3a2b1c4d
    assert encode_rle("aaabbcdddd") == "3a2b1c4d"

def test_encode_rle_with_numbers_as_chars():
    """Test encoding input that contains digits, ensuring they are treated as characters."""
    # FIX: Test if digits are handled correctly as characters in the RLE process.
    # Input: 112223
    # Expected: 2123
    assert encode_rle("112223") == "2123"

def test_encode_rle_with_special_characters():
    """Test encoding input with special characters."""
    # FIX: Test handling of non-alphanumeric characters.
    # Input: !@#!@
    # Expected: 1!1@1#1!1@
    assert encode_rle("!@#!@") == "1!1@1#1!1@"

def test_encode_rle_boundary_long_run():
    """Test an edge case with a very long run to check for potential overflow/logic errors (though Python handles large ints)."""
    # FIX: Test a very long run.
    long_run = 'x' * 1000
    assert encode_rle(long_run) == "1000x"

def test_decode_rle_empty_input():
    """Test decoding an empty string input, which should return an empty string."""
    # FIX: This test seems to pass based on previous output, but it's a fundamental edge case.
    assert decode_rle("") == ''

def test_decode_rle_single_run():
    """Test decoding an input consisting of a single run."""
    # FIX: Test decoding a simple run.
    assert decode_rle("3a") == "aaa"

def test_decode_rle_multiple_runs():
    """Test decoding an input with multiple distinct runs."""
    # FIX: Test decoding a sequence with multiple runs.
    # Input: 2a1b3c
    # Expected: aa + b + ccc = aabccc
    assert decode_rle("2a1b3c") == "aabccc"

def test_decode_rle_mixed_digits_and_chars():
    """Test decoding an input where counts are mixed with characters."""
    # FIX: Test decoding where counts are multi-digit and characters are mixed.
    # Input: 10a2b3c
    # Expected: a repeated 10 times + b repeated 2 times + c repeated 3 times