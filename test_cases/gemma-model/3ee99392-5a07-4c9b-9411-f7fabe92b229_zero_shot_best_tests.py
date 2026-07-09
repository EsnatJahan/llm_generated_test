import pytest
from source_module import encode_rle, decode_rle

def test_encode_rle_empty_input():
    """Test encoding an empty string returns an empty string."""
    assert encode_rle("") == ""

def test_encode_rle_single_character():
    """Test encoding a single character."""
    assert encode_rle("a") == "1a"

def test_encode_rle_uniform_characters():
    """Test encoding a string with all the same characters."""
    assert encode_rle("aaaaa") == "5a"

def test_encode_rle_mixed_characters_simple():
    """Test encoding a simple sequence with alternating characters."""
    # Input: "aabbaa" -> (2a, 2b, 2a)
    # Trace:
    # a: prev_ch='', count=1, prev_ch='a'
    # a: count=2
    # b: ch != prev_ch. encoded_str += "2a". count=1, prev_ch='b'
    # b: count=2
    # a: ch != prev_ch. encoded_str += "2b". count=1, prev_ch='a'
    # a: count=2
    # End: encoded_str += "2a"
    # Expected: "2a2b2a"
    assert encode_rle("aabbaa") == "2a2b2a"

def test_encode_rle_mixed_characters_complex():
    """Test encoding a complex sequence with varying runs."""
    # Input: "aaabbcdddd"
    # a: count=3
    # b: encoded_str += "3a". count=1, prev_ch='b'
    # b: count=2
    # c: encoded_str += "2b". count=1, prev_ch='c'
    # d: encoded_str += "1c". count=1, prev_ch='d'
    # d: count=2
    # d: count=3
    # d: count=4
    # End: encoded_str += "4d"
    # Expected: "3a2b1c4d"
    assert encode_rle("aaabbcdddd") == "3a2b1c4d"

def test_encode_rle_all_different_characters():
    """Test encoding a string where every character is unique."""
    # Input: "abcde"
    # Expected: "1a1b1c1d1e"
    assert encode_rle("abcde") == "1a1b1c1d1e"

def test_encode_rle_with_numbers_as_chars():
    """Test encoding input containing digits."""
    # Input: "112223"
    # Expected: "21223" (Assuming '1' is a character)
    assert encode_rle("112223") == "21223"

def test_decode_rle_empty_input():
    """Test decoding an empty string returns an empty string."""
    assert decode_rle("") == ""

def test_decode_rle_single_run():
    """Test decoding a string with a single run."""
    # Encoded: "3a" -> Decoded: "aaa"
    assert decode_rle("3a") == "aaa"

def test_decode_rle_multiple_runs():
    """Test decoding a string with multiple runs."""
    # Encoded: "2a1b3c" -> Decoded: "aa" + "b" + "ccc" = "aabccc"
    assert decode_rle("2a1b3c") == "aabccc"

def test_decode_rle_single_character_run():
    """Test decoding a sequence where every character is unique (count is 1)."""
    # Encoded: "1a1b1c" -> Decoded: "abc"
    assert decode_rle("1a1b1c") == "abc"

def test_decode_rle_long_run():
    """Test decoding a long run."""
    # Encoded: "10x" -> Decoded: "xxxxxxxxxx" (10 'x's)
    assert decode_rle("10x") == "x" * 10