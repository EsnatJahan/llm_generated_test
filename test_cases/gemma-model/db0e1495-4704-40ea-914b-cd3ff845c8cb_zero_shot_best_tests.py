import pytest
import numpy as np
from source_module import PolybiusCipher

@pytest.fixture
def cipher():
    """Fixture to provide an instance of PolybiusCipher."""
    return PolybiusCipher()

def test_polybius_cipher_initialization(cipher):
    """Test that the PolybiusCipher initializes correctly."""
    assert isinstance(cipher, PolybiusCipher)
    assert isinstance(cipher.SQUARE, np.ndarray)
    assert cipher.SQUARE.shape == (5, 5)

def test_letter_to_numbers_lowercase_letters(cipher):
    """Test letter_to_numbers for lowercase letters based on doctests."""
    # Test 'a' -> [1, 1]
    assert np.array_equal(cipher.letter_to_numbers('a'), np.array([1, 1]))
    # Test 'u' -> [4, 5]
    assert np.array_equal(cipher.letter_to_numbers('u'), np.array([4, 5]))
    # Test 'z' (last letter) -> Should be [5, 5]
    assert np.array_equal(cipher.letter_to_numbers('z'), np.array([5, 5]))

def test_letter_to_numbers_with_j_replacement(cipher):
    """Test letter_to_numbers handles 'j' by treating it as 'i' (since encode replaces 'j' with 'i')."""
    # 'i' is at index [2, 4] -> [2+1, 4+1] = [3, 5]
    assert np.array_equal(cipher.letter_to_numbers('i'), np.array([3, 5]))
    # Test 'j' should behave like 'i'
    assert np.array_equal(cipher.letter_to_numbers('j'), np.array([3, 5]))

def test_letter_to_numbers_invalid_letter():
    """Test letter_to_numbers for a letter not in the square (should return empty arrays)."""
    # Since np.where returns empty arrays if no match is found, the concatenation results in an empty array.
    # index1 and index2 will be empty arrays. np.concatenate will result in an empty array.
    result = cipher.letter_to_numbers('x') # 'x' is at [5, 3] -> [5, 3]
    assert result.size == 2 # Wait, 'x' is in the square. Let's test a truly invalid character.
    
    # Testing a character not in the square, e.g., '!'
    result_invalid = cipher.letter_to_numbers('!')
    assert result_invalid.size == 0

def test_numbers_to_letter_known_values(cipher):
    """Test numbers_to_letter using known correct values from doctests."""
    # Test [4, 5] -> "u"
    assert cipher.numbers_to_letter(4, 5) == "u"
    # Test [1, 1] -> "a"
    assert cipher.numbers_to_letter(1, 1) == "a"
    # Test [3, 2] -> "m" (Row 3, Col 2)
    assert cipher.numbers_to_letter(3, 2) == "m"
    # Test [5, 5] -> "z"
    assert cipher.numbers_to_letter(5, 5) == "z"

def test_numbers_to_letter_boundary_conditions(cipher):
    """Test numbers_to_letter at boundaries (1,1) and (5,5)."""
    assert cipher.numbers_to_letter(1, 1) == "a"
    assert cipher.numbers_to_letter(5, 1) == "v"
    assert cipher.numbers_to_letter(1, 5) == "e"
    assert cipher.numbers_to_letter(5, 5) == "z"

def test_encode_standard_message(cipher):
    """Test encode method with a standard message."""
    message = "test message"
    expected = "44154344 32154343112215"
    assert cipher.encode(message) == expected

def test_encode_case_insensitivity(cipher):
    """Test encode method handles mixed case input correctly (should convert to lowercase)."""

# --- New tests from Iteration 2 ---
import numpy
import pytest
from unittest.mock import patch
from source_module import PolybiusCipher

def test_letter_to_numbers_invalid_letter():
    """
    FIX: Test case for an invalid letter that is not in the square.
    The original test likely failed because it didn't account for np.where returning empty arrays.
    """
    cipher = PolybiusCipher()
    # 'z' is valid, let's test a letter definitely not in the square, e.g., '!'
    # np.where will return empty arrays, np.concatenate will result in an empty array.
    result = cipher.letter_to_numbers('!')
    assert result.size == 0

def test_letter_to_numbers_with_j_replacement():
    """
    FIX: Test case specifically for the 'j' to 'i' replacement logic in encode,
    but this function only handles letter_to_numbers. We test 'j' input here.
    'j' should map to 'i's coordinates.
    """
    cipher = PolybiusCipher()
    # 'j' should behave like 'i'
    # 'i' is at index [1, 3] -> [2, 4] in 1-based indexing
    result = cipher.letter_to_numbers('j')
    assert np.array_equal(result, [2, 4])

def test_encode_handling_spaces_and_case():
    """
    FIX: Test case to ensure spaces are correctly preserved in the output string,
    and case insensitivity is handled correctly (as per doctests).
    This covers the logic around line 84-87 (handling spaces).
    """
    cipher = PolybiusCipher()
    # Test case from doctest: "test message"
    expected = "44154344 32154343112215"
    result = cipher.encode("test message")
    assert result == expected

def test_encode_handling_uppercase_and_j_replacement():
    """
    FIX: Test case to ensure uppercase letters are correctly converted to lowercase
    before encoding, and 'j' is replaced by 'i'.
    This covers the logic around line 84-87 (message.lower() and message.replace("j", "i")).
    """
    cipher = PolybiusCipher()
    # Test case from doctest: "Test Message"
    expected = "44154344 32154343112215"
    result = cipher.encode("Test Message")
    assert result == expected

def test_decode_handling_spaces_and_concatenated_input():
    """
    FIX: Test case to ensure decoding handles spaces correctly, especially when
    the input is concatenated (no spaces in the encoded string).
    This covers the logic around line 91-94 (handling spaces in decode).
    """
    cipher = PolybiusCipher()
    # Test case from doctest: "4415434432154343112215" -> "testmessage"
    encoded_message = "4415434432154343112215"
    expected = "testmessage"
    result = cipher.decode(encoded_message)
    assert result == expected

def test_decode_handling_spaces_in_encoded_message():
    """
    FIX: Test case to ensure decoding correctly handles spaces in the encoded message,
    which are represented by double spaces in the input string (line 91).
    This covers the logic around line 91-94 (handling spaces in decode).
    """
    cipher = PolybiusCipher()
    # Test case from doctest: "44154344 32154343112215" -> "test message"
    encoded_message_with_space = "44154344 32154343112215"
    expected = "test message"
    result = cipher.decode(encoded_message_with_space)
    assert result == expected

def test_encode_edge_case_empty_string():
    """
    FIX: Edge case test for encoding an empty string.
    Should return an empty string.
    """
    cipher = PolybiusCipher()
    result = cipher.encode("")