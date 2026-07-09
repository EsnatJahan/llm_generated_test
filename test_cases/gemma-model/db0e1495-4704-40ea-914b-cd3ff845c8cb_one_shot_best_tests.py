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

def test_letter_to_numbers_a(cipher):
    """Test letter_to_numbers for 'a' based on documentation."""
    result = cipher.letter_to_numbers('a')
    assert np.array_equal(result, [1, 1])

def test_letter_to_numbers_u(cipher):
    """Test letter_to_numbers for 'u' based on documentation."""
    result = cipher.letter_to_numbers('u')
    assert np.array_equal(result, [4, 5])

def test_letter_to_numbers_z(cipher):
    """Test letter_to_numbers for 'z' (last letter in the square)."""
    # 'z' is at row 5, col 5 (index 4, 4) -> [5, 5]
    result = cipher.letter_to_numbers('z')
    assert np.array_equal(result, [5, 5])

def test_letter_to_numbers_i_to_k_handling(cipher):
    """Test letter_to_numbers for 'i' and 'k' (handling the shared row/column structure)."""
    # 'i' is at index (1, 3) -> [2, 4]
    result_i = cipher.letter_to_numbers('i')
    assert np.array_equal(result_i, [2, 4])
    # 'k' is at index (1, 4) -> [2, 5]
    result_k = cipher.letter_to_numbers('k')
    assert np.array_equal(result_k, [2, 5])

def test_numbers_to_letter_a(cipher):
    """Test numbers_to_letter for [1, 1] which should be 'a'."""
    result = cipher.numbers_to_letter(1, 1)
    assert result == "a"

def test_numbers_to_letter_u(cipher):
    """Test numbers_to_letter for [4, 5] which should be 'u'."""
    result = cipher.numbers_to_letter(4, 5)
    assert result == "u"

def test_numbers_to_letter_z(cipher):
    """Test numbers_to_letter for [5, 5] which should be 'z'."""
    result = cipher.numbers_to_letter(5, 5)
    assert result == "z"

def test_numbers_to_letter_b(cipher):
    """Test numbers_to_letter for [1, 2] which should be 'b'."""
    result = cipher.numbers_to_letter(1, 2)
    assert result == "b"

def test_encode_standard_message(cipher):
    """Test the encode method with a standard message."""
    message = "test message"
    expected = "44154344 32154343112215"
    assert cipher.encode(message) == expected

def test_encode_case_insensitivity(cipher):
    """Test that encode handles uppercase letters correctly."""
    message = "Test Message"
    expected = "44154344 32154343112215"
    assert cipher.encode(message) == expected

def test_encode_with_j_to_i_replacement(cipher):
    """Test that 'j' is correctly replaced by 'i' before encoding."""
    # 'j' maps to 'i' ([2, 4])
    message = "jungle"
    # j -> i (2,4), u (4,5), n (3,3), g (2,2), l (3,1), e (1,5)
    # Expected: 244533223115

# --- New tests from Iteration 2 ---
import numpy
import pytest
from unittest.mock import patch
from source_module import PolybiusCipher

def test_letter_to_numbers_edge_case_start_of_square():
    """
    FIX: Test the first letter 'a' to ensure correct indexing (1, 1) is returned,
    covering the start of the square logic.
    """
    cipher = PolybiusCipher()
    result = cipher.letter_to_numbers('a')
    assert result.tolist() == [1, 1]

def test_letter_to_numbers_edge_case_end_of_square():
    """
    FIX: Test the last letter 'z' to ensure correct indexing is returned,
    covering the end of the square logic.
    """
    cipher = PolybiusCipher()
    # 'z' is at index [4, 4] in SQUARE, so numbers should be [5, 5]
    result = cipher.letter_to_numbers('z')
    assert result.tolist() == [5, 5]

def test_numbers_to_letter_boundary_case_top_left():
    """
    FIX: Test the top-left corner coordinates (1, 1) to ensure correct letter 'a' is returned.
    """
    cipher = PolybiusCipher()
    result = cipher.numbers_to_letter(1, 1)
    assert result == "a"

def test_numbers_to_letter_boundary_case_bottom_right():
    """
    FIX: Test the bottom-right corner coordinates (5, 5) to ensure correct letter 'z' is returned.
    """
    cipher = PolybiusCipher()
    result = cipher.numbers_to_letter(5, 5)
    assert result == "z"

def test_encode_with_spaces_and_mixed_case():
    """
    FIX: Test the encode function with a mixed-case message containing spaces,
    ensuring lowercasing and space preservation logic works correctly.
    """
    cipher = PolybiusCipher()
    # Based on doctest: "test message" -> "44154344 32154343112215"
    expected = "44154344 32154343112215"
    result = cipher.encode("Test Message")
    assert result == expected

def test_encode_with_j_to_i_replacement():
    """
    FIX: Test the encode function specifically checking the 'j' to 'i' replacement rule.
    """
    cipher = PolybiusCipher()
    # 'j' should be treated as 'i'. 'i' maps to [2, 4] -> "24"
    # 'j' -> 'i' -> "24"
    result = cipher.encode("jungle")
    # j(i) u(4,5) n(3,3) g(2,2) l(3,1) e(1,5)
    # i(2,4) u(4,5) n(3,3) g(2,2) l(3,1) e(1,5)
    # Expected: 244533223115
    assert result == "244533223115"

def test_decode_with_spaces_and_mixed_format():
    """
    FIX: Test the decode function with the standard spaced format, ensuring spaces are correctly restored.
    """
    cipher = PolybiusCipher()
    encoded_message = "44154344 32154343112215"
    expected = "test message"
    result = cipher.decode(encoded_message)
    assert result == expected

def test_decode_without_spaces_concatenated():
    """
    FIX: Test the decode function with a concatenated message (no spaces in input),
    ensuring it correctly decodes without inserting spaces.
    """
    cipher = PolybiusCipher()
    # Based on doctest: "4415434432154343112215" -> "testmessage"
    encoded_message = "4415434432154343112215"
    expected = "testmessage"
    result = cipher.decode(encoded_message)
    assert result == expected