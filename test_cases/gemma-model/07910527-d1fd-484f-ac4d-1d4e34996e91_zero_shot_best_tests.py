import pytest
from source_module import run_length_encode, run_length_decode

def test_run_length_encode_complex_case():
    """Tests run_length_encode with a complex string based on doctest example."""
    text = "AAADDDDDDFFFCCCAAVVVV"
    expected = [('A', 3), ('D', 6), ('F', 3), ('C', 3), ('A', 2), ('V', 4)]
    assert run_length_encode(text) == expected

def test_run_length_encode_mixed_characters():
    """Tests run_length_encode with mixed characters and varying runs."""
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

def test_run_length_encode_all_same_character():
    """Tests run_length_encode where the entire string is one character."""
    text = "XXXXX"
    expected = [('X', 5)]
    assert run_length_encode(text) == expected

def test_run_length_encode_no_repeats():
    """Tests run_length_encode where no characters repeat consecutively."""
    text = "ABCDE"
    expected = [('A', 1), ('B', 1), ('C', 1), ('D', 1), ('E', 1)]
    assert run_length_encode(text) == expected

def test_run_length_encode_empty_string():
    """Tests run_length_encode with an empty string."""
    text = ""
    expected = []
    assert run_length_encode(text) == expected

def test_run_length_encode_string_with_single_run_at_end():
    """Tests run_length_encode where the last character starts a new run."""
    text = "AAAB"
    expected = [('A', 3), ('B', 1)]
    assert run_length_encode(text) == expected

def test_run_length_encode_string_with_single_run_at_start():
    """Tests run_length_encode where the first character starts a run."""
    text = "BBBAA"
    expected = [('B', 3), ('A', 2)]
    assert run_length_encode(text) == expected

def test_run_length_decode_complex_case():
    """Tests run_length_decode with a complex encoded list based on doctest example."""
    encoded = [('A', 4), ('B', 3), ('C', 2), ('D', 1), ('A', 2)]
    expected = 'AAAABBBCCDAA'
    assert run_length_decode(encoded) == expected

def test_run_length_decode_single_character():
    """Tests run_length_decode with a single run."""
    encoded = [('A', 1)]
    expected = 'A'
    assert run_length_decode(encoded) == expected

def test_run_length_decode_two_identical_characters():
    """Tests run_length_decode with a run of length 2."""
    encoded = [('A', 2)]
    expected = 'AA'
    assert run_length_decode(encoded) == expected

def test_run_length_decode_simple_case():
    """Tests run_length_decode with a simple encoded list."""
    encoded = [('X', 3), ('Y', 2)]
    expected = 'XXYY'
    assert run_length_decode(encoded) == expected

def test_run_length_decode_empty_encoded_list():
    """Tests run_length_decode with an empty list."""
    encoded = []
    expected = ""
    assert run_length

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import run_length_encode, run_length_decode

def test_run_length_encode_complex_case():
    """Test run_length_encode with a complex string containing multiple character runs."""
    # FIX: This test verifies the documented complex case.
    text = "AAADDDDDDFFFCCCAAVVVV"
    expected = [('A', 3), ('D', 6), ('F', 3), ('C', 3), ('A', 2), ('V', 4)]
    assert run_length_encode(text) == expected

def test_run_length_encode_single_character():
    """Test run_length_encode with a single character string."""
    # FIX: This test verifies the documented single character case.
    text = "A"
    expected = [('A', 1)]
    assert run_length_encode(text) == expected

def test_run_length_encode_two_identical_characters():
    """Test run_length_encode with exactly two identical characters."""
    # FIX: This test verifies the documented two identical characters case.
    text = "AA"
    expected = [('A', 2)]
    assert run_length_encode(text) == expected

def test_run_length_encode_empty_string():
    """Test run_length_encode with an empty string (edge case)."""
    # FIX: This test verifies the behavior for an empty input string.
    text = ""
    expected = []
    assert run_length_encode(text) == expected

def test_run_length_encode_no_repeats():
    """Test run_length_encode where no characters repeat consecutively."""
    # FIX: This test verifies the case where every character is unique or only appears once consecutively.
    text = "ABCDE"
    expected = [('A', 1), ('B', 1), ('C', 1), ('D', 1), ('E', 1)]
    assert run_length_encode(text) == expected

def test_run_length_encode_mixed_characters():
    """Test run_length_encode with mixed characters and varying run lengths."""
    # FIX: This test verifies a general mixed case not explicitly listed in docs but necessary for coverage.
    text = "AABBCDAA"
    expected = [('A', 2), ('B', 2), ('C', 1), ('D', 1), ('A', 2)]
    assert run_length_encode(text) == expected

def test_run_length_encode_all_same_character():
    """Test run_length_encode where the entire string consists of the same character."""
    # FIX: This test verifies the case where the entire string is one character type.
    text = "XXXXX"
    expected = [('X', 5)]
    assert run_length_encode(text) == expected

def test_run_length_encode_boundary_case_two_chars():
    """Test run_length_encode with exactly two characters, identical."""
    # FIX: This tests the boundary condition where the input length is minimal for a run.
    text = "XX"
    expected = [('X', 2)]
    assert run_length_encode(text) == expected

def test_run_length_encode_boundary_case_two_chars_different():
    """Test run_length_encode with exactly two characters, different."""
    # FIX: This tests the boundary condition where the input length is minimal for two distinct runs.
    text = "XY"
    expected = [('X', 1), ('Y', 1)]
    assert run_length_encode(text) == expected

def test_run_length_decode_complex_case():
    """Test run_length_decode with a complex encoded list."""
    # FIX: This test verifies the documented complex decoding case.
    encoded = [('A', 4), ('B', 3), ('C', 2), ('D', 1), ('A', 2)]
    expected = 'AAAABBBCCDAA'
    assert run_length_decode(encoded) == expected

def test_run_length_decode_single_char():
    """Test run_length_decode with a single run."""
    # FIX: This test verifies the documented single run decoding case.
    encoded = [('A', 1)]
    expected = 'A'