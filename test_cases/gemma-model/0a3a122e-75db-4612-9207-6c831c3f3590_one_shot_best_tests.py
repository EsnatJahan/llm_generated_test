import pytest
from source_module import is_isogram

def test_is_isogram_true_case_from_docstring():
    """Tests the is_isogram function with a known isogram from the docstring."""
    assert is_isogram('Uncopyrightable') is True

def test_is_isogram_false_case_from_docstring():
    """Tests the is_isogram function with a known non-isogram from the docstring."""
    assert is_isogram('allowance') is False

def test_is_isogram_simple_isogram():
    """Tests a simple word that is an isogram."""
    assert is_isogram('alphabet') is True

def test_is_isogram_simple_non_isogram():
    """Tests a simple word that is not an isogram due to repeated letters."""
    assert is_isogram('hello') is False

def test_is_isogram_case_insensitivity():
    """Tests that the function handles mixed case correctly (case-insensitive check)."""
    assert is_isogram('AbcBa') is False  # a, b, c, b, a -> sorted: a, a, b, b, c (length 5, set length 3)
    assert is_isogram('AbCdEfG') is True

def test_is_isogram_empty_string():
    """Tests the behavior with an empty string."""
    assert is_isogram('') is True

def test_is_isogram_string_with_numbers_raises_value_error():
    """Tests that a string containing non-alphabetic characters raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        is_isogram('copy1')
    assert "String must only contain alphabetic characters." in str(excinfo.value)

def test_is_isogram_string_with_spaces_raises_value_error():
    """Tests that a string containing spaces raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        is_isogram('word one')
    assert "String must only contain alphabetic characters." in str(excinfo.value)

def test_is_isogram_string_with_symbols_raises_value_error():
    """Tests that a string containing symbols raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        is_isogram('word!')
    assert "String must only contain alphabetic characters." in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_isogram

def test_is_isogram_edge_case_all_uppercase():
    """
    FIX: Test an edge case where the input string is entirely uppercase,
    ensuring case insensitivity works correctly as per the implementation (string.lower()).
    """
    assert is_isogram('ABCDE') is True

def test_is_isogram_empty_string():
    """
    Test the edge case of an empty string. An empty string contains no repeated letters,
    and it passes the isalpha check vacuously (or rather, the check fails if we strictly
    interpret the requirement, but the current code handles it: all([]) is True, sorted([]) is [], len([]) == len(set([])) == 0).
    """
    assert is_isogram('') is True

def test_is_isogram_single_letter():
    """
    Test the boundary condition of a single letter, which should always be an isogram.
    """
    assert is_isogram('a') is True

def test_is_isogram_case_insensitivity_complex():
    """
    Test a complex case involving mixed casing and repeated letters that should be ignored due to lowercasing.
    """
    assert is_isogram('AaBbA') is False  # a, a, b, b -> sorted: ['a', 'a', 'b', 'b']. len=4, set=2. False.

def test_is_isogram_non_alphabetic_characters_raises_value_error():
    """
    Test the explicit requirement that the function must raise a ValueError if non-alphabetic
    characters are present, based on the docstring example 'copy1'.
    """
    with pytest.raises(ValueError, match="String must only contain alphabetic characters."):
        is_isogram('copy1')

def test_is_isogram_string_with_spaces_raises_value_error():
    """
    Test another non-alphabetic character (space) to ensure the ValueError is raised.
    """
    with pytest.raises(ValueError, match="String must only contain alphabetic characters."):
        is_isogram('isogram word')

def test_is_isogram_complex_isogram():
    """
    Test a longer, complex isogram to ensure the set/length comparison works correctly.
    """
    assert is_isogram('abcdefgh') is True

def test_is_isogram_non_isogram_with_repeated_letters():
    """
    Test a clear non-isogram case with repeated letters, ensuring the logic correctly identifies duplicates.
    """
    assert is_isogram('hello') is False  # h, e, l, l, o -> sorted: ['e', 'h', 'l', 'l', 'o']. len=5, set=4. False.

def test_is_isogram_non_isogram_with_case_variation():
    """
    Test a non-isogram where case variation is the only difference, ensuring it fails correctly.
    """
    assert is_isogram('AppleA') is False  # a, p, p, l, e, a -> sorted: ['a', 'a', 'e', 'l', 'p', 'p']. len=6, set=5. False.