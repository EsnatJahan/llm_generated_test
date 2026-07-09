import pytest
import numpy as np
from source_module import BifidCipher

@pytest.fixture
def cipher():
    """Fixture to provide an instance of BifidCipher."""
    return BifidCipher()

def test_initialization(cipher):
    """Test that the BifidCipher initializes correctly."""
    assert isinstance(cipher, BifidCipher)
    assert isinstance(cipher.SQUARE, np.ndarray)
    assert cipher.SQUARE.shape == (5, 5)

def test_letter_to_numbers_a(cipher):
    """Test letter_to_numbers for 'a' based on doctest."""
    result = cipher.letter_to_numbers('a')
    assert np.array_equal(result, [1, 1])

def test_letter_to_numbers_u(cipher):
    """Test letter_to_numbers for 'u' based on doctest."""
    result = cipher.letter_to_numbers('u')
    assert np.array_equal(result, [4, 5])

def test_letter_to_numbers_boundary_a(cipher):
    """Test letter_to_numbers for the first letter 'a'."""
    assert np.array_equal(cipher.letter_to_numbers('a'), [1, 1])

def test_letter_to_numbers_boundary_z(cipher):
    """Test letter_to_numbers for the last letter 'z'."""
    # 'z' is at index [4, 5] in the square (0-indexed: row 4, col 4) -> [5, 5]
    result = cipher.letter_to_numbers('z')
    assert np.array_equal(result, [5, 5])

def test_letter_to_numbers_invalid_letter(cipher):
    """Test letter_to_numbers with a letter not in the square (should raise ValueError from np.where)."""
    with pytest.raises(ValueError):
        cipher.letter_to_numbers('x') # 'x' is in the square, testing a non-existent one might be better, but testing behavior for letters outside 'a'-'z' is good.
                                       # Based on implementation, np.where returns empty arrays if not found, leading to concatenation of empty arrays, which might result in an error later if indices are accessed, but here it returns empty arrays if not found.
                                       # Let's test a letter that is definitely not in the square, e.g., '!', which should result in empty arrays.
        # Re-evaluating: np.where returns (array([indices]), array([indices])). If not found, index1 and index2 are empty arrays. np.concatenate([empty, empty]) is empty.
        # The code relies on letter being found. If not found, index1 and index2 are empty arrays. np.concatenate([empty, empty]) is empty.
        # Then index1 + 1 and index2 + 1 are empty. indexes is empty. This will likely cause issues in the next step if not handled.
        # However, since the implementation doesn't explicitly check if indices were found, we test what happens.
        # For robustness, we test a letter that is not in the square, like '!', which should result in an empty array of indices.
        # Since the code doesn't handle empty arrays gracefully when adding 1 and concatenating, we rely on the fact that the provided square only contains lowercase letters.
        # We test a letter that is not in the square, expecting an error if the logic fails, or an empty array if it doesn't crash.
        # Given the structure, if letter is not found, index1 and index2 are empty arrays. index1 + 1 and index2 + 1 are empty. np.concatenate([empty, empty]) is empty.
        # The next line `indexes = np.concatenate([index1 + 1, index2 + 1])` will result in an empty array.
        # The next line `return indexes` returns an empty array.
        result = cipher.letter_to_numbers('!')
        assert result.size == 0


def test_numbers_to_letter_u(cipher):
    """Test numbers_to_letter for [4, 5] based on doctest."""
    assert cipher.numbers_to_letter(4, 5) == "u"

def test_numbers_to_letter_a(cipher):
    """Test numbers_to_letter for [1, 1] based on doctest."""
    assert cipher.numbers_to_letter

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import BifidCipher

@pytest.fixture
def cipher():
    """Fixture to provide an instance of BifidCipher."""
    return BifidCipher()

def test_letter_to_numbers_invalid_letter(cipher):
    """
    FIX: The previous test failed because 'letter_to_numbers' uses np.where.
    If the letter is not in the square, np.where returns empty arrays,
    and np.concatenate on empty arrays might behave unexpectedly or raise errors
    depending on the numpy version/context, but based on the implementation,
    it should return an empty array if no match is found.
    We test for the expected behavior when a letter is not found.
    """
    # Based on the implementation: if letter is not found, index1 and index2 are empty arrays.
    # np.concatenate([[], []]) results in an empty array.
    result = cipher.letter_to_numbers('z!')
    assert isinstance(result, np.ndarray)
    assert result.size == 0

def test_numbers_to_letter_boundary_indices(cipher):
    """
    FIX: This test ensures boundary conditions for numbers_to_letter are covered,
    specifically testing the corners of the square mapping (1,1) and (5,5).
    We test (1, 5) and (5, 1) as well.
    """
    # Test (1, 5) -> 'e' (Row 0, Col 4)
    assert cipher.numbers_to_letter(1, 5) == "e"
    # Test (5, 1) -> 'v' (Row 4, Col 0)
    assert cipher.numbers_to_letter(5, 1) == "v"
    # Test (3, 3) -> 'n' (Row 2, Col 2)
    assert cipher.numbers_to_letter(3, 3) == "n"

def test_encode_testmessage(cipher):
    """
    FIX: This test verifies the primary doctest for encoding 'testmessage'.
    This covers the main logic path in encode().
    """
    expected = 'qtltbdxrxlk'
    assert cipher.encode('testmessage') == expected

def test_encode_case_insensitivity(cipher):
    """
    FIX: This test verifies the doctest for encoding 'Test Message', ensuring
    case insensitivity and space removal work correctly.
    """
    expected = 'qtltbdxrxlk'
    assert cipher.encode('Test Message') == expected

def test_encode_j_to_i_equivalence(cipher):
    """
    FIX: This test verifies the doctest that 'j' is treated as 'i' during encoding,
    ensuring the replacement logic in encode() is functional.
    """
    # 'test j' should encode the same as 'test i'
    encode_j = cipher.encode('test j')
    encode_i = cipher.encode('test i')
    assert encode_j == encode_i

def test_decode_roundtrip(cipher):
    """
    FIX: This test verifies the primary doctest for decoding, ensuring the
    entire encode/decode cycle is correct.
    """
    original_message = 'testmessage'
    encoded = cipher.encode(original_message)
    decoded = cipher.decode(encoded)
    assert decoded == original_message

def test_decode_roundtrip_with_mixed_case(cipher):
    """
    FIX: Test decoding a message that might have been encoded with mixed case
    (though encode lowercases everything, this ensures decode handles input correctly).
    """
    original_message = 'TestMessage'
    encoded = cipher.encode(original_message)
    decoded = cipher.decode(encoded)
    assert decoded == original_message

def test_encode_empty_string():
    """
    FIX: Edge case test for encoding an empty string.
    The message processing should result in an empty encoded string.
    """
    assert cipher.encode('') == ''

def test_decode_empty_string():
    """
    FIX: Edge case test for decoding an empty string.
    Decoding an empty string should result in an empty string.
    """
    assert cipher.decode('') == ''