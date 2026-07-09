import pytest
from source_module import run_length_encode, run_length_decode

def test_run_length_encode_example_1():
    """Tests run_length_encode with a complex string example."""
    text = "AAAABBBCCDAA"
    expected = [('A', 4), ('B', 3), ('C', 2), ('D', 1), ('A', 2)]
    assert run_length_encode(text) == expected

def test_run_length_encode_single_character():
    """Tests run_length_encode with a single character string."""
    text = "A"
    expected = [('A', 1)]
    assert run_length_encode(text) == expected

def test_run_length_encode_two_identical_characters():
    """Tests run_length_encode with two identical characters."""
    text = "AA"
    expected = [('A', 2)]
    assert run_length_encode(text) == expected

def test_run_length_encode_complex_example():
    """Tests run_length_encode with a longer, complex string example."""
    text = "AAADDDDDDFFFCCCAAVVVV"
    expected = [('A', 3), ('D', 6), ('F', 3), ('C', 3), ('A', 2), ('V', 4)]
    assert run_length_encode(text) == expected

def test_run_length_encode_no_repeats():
    """Tests run_length_encode when no characters repeat (all counts should be 1)."""
    text = "ABCDE"
    expected = [('A', 1), ('B', 1), ('C', 1), ('D', 1), ('E', 1)]
    assert run_length_encode(text) == expected

def test_run_length_encode_empty_string():
    """Tests run_length_encode with an empty string."""
    text = ""
    expected = []
    assert run_length_encode(text) == expected

def test_run_length_encode_all_same_character():
    """Tests run_length_encode when the entire string consists of the same character."""
    text = "XXXXX"
    expected = [('X', 5)]
    assert run_length_encode(text) == expected

def test_run_length_decode_example_1():
    """Tests run_length_decode with the encoded list from the first example."""
    encoded = [('A', 4), ('B', 3), ('C', 2), ('D', 1), ('A', 2)]
    text = 'AAAABBBCCDAA'
    assert run_length_decode(encoded) == text

def test_run_length_decode_single_character():
    """Tests run_length_decode with the encoded list for a single character."""
    encoded = [('A', 1)]
    text = 'A'
    assert run_length_decode(encoded) == text

def test_run_length_decode_two_characters():
    """Tests run_length_decode with the encoded list for two identical characters."""
    encoded = [('A', 2)]
    text = 'AA'
    assert run_length_decode(encoded) == text

def test_run_length_decode_complex_example():
    """Tests run_length_decode with the encoded list from the complex example."""
    encoded = [('A', 3), ('D', 6), ('F', 3), ('C', 3), ('A', 2), ('V', 4)]
    text = 'AAADDDDDDFFFCCCAAVVVV'
    assert run_length_decode(encoded) == text

def test_run_length_decode_empty_input():
    """Tests run_length_decode with an empty list of encoded data."""
    encoded = []
    text = ""
    assert run_length_decode(encoded) == text

def test_run_length_decode_list_with_single_run():
    """Tests decoding a list containing only one run."""
    encoded = [('Z', 10)]
    text = 'ZZZZZZZZZZ'
    assert run_length_decode(encoded) == text