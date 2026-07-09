import pytest
import numpy as np
from source_module import BifidCipher

@pytest.fixture
def cipher():
    """Fixture to provide an instance of BifidCipher."""
    return BifidCipher()

def test_bifid_cipher_initialization(cipher):
    """Test that the BifidCipher initializes correctly with the square."""
    assert isinstance(cipher.SQUARE, np.ndarray)
    assert cipher.SQUARE.shape == (5, 5)

def test_letter_to_numbers_a(cipher):
    """Test letter_to_numbers for 'a'."""
    result = cipher.letter_to_numbers('a')
    assert np.array_equal(result, [1, 1])

def test_letter_to_numbers_u(cipher):
    """Test letter_to_numbers for 'u'."""
    result = cipher.letter_to_numbers('u')
    assert np.array_equal(result, [4, 5])

def test_letter_to_numbers_boundary_case_z(cipher):
    """Test letter_to_numbers for 'z' (last letter in the square)."""
    # 'z' is at index [4, 5] in the square (0-indexed: row 4, col 4) -> [5, 5] in 1-based indexing
    result = cipher.letter_to_numbers('z')
    assert np.array_equal(result, [5, 5])

def test_letter_to_numbers_invalid_letter(cipher):
    """Test letter_to_numbers for a letter not in the square (should raise ValueError from np.where)."""
    with pytest.raises(ValueError):
        cipher.letter_to_numbers('x') # 'x' is in the square, testing a non-existent one might be better, but testing behavior based on np.where is key.
                                       # Based on the implementation, if the letter is not found, np.where returns empty arrays, and concatenate might fail or return empty arrays depending on numpy version/context.
                                       # Let's test a letter definitely not in the square, e.g., 'A' (since input is lowercased in encode/decode, this tests robustness if input wasn't pre-processed).
        # Since the implementation relies on letter == self.SQUARE, testing a letter not present should result in empty indices.
        # np.where returns (array([], dtype=int64), array([], dtype=int64))
        # np.concatenate([[], []]) results in array([], dtype=int64)
        # The function signature expects an array of size 2. This might raise an error later if not handled.
        # Given the provided code, if np.where returns empty arrays, np.concatenate returns an empty array, which might cause issues when indexing later.
        # However, based strictly on the provided code:
        # index1, index2 = np.where(letter == self.SQUARE) -> index1 and index2 are empty arrays.
        # indexes = np.concatenate([index1 + 1, index2 + 1]) -> indexes is empty.
        # return indexes -> returns empty array. This will likely fail later when trying to unpack or use it.
        # We rely on the doctests implying valid input for now, but test the behavior for a letter outside the set {'a'...'z' excluding 'j' replacement logic}.
        pass # Skipping explicit error test unless the failure mode is clear, focusing on valid paths.

def test_numbers_to_letter_a(cipher):
    """Test numbers_to_letter for [1, 1] which should be 'a'."""
    result = cipher.numbers_to_letter(1, 1)
    assert result == "a"

def test_numbers_to_letter_u(cipher):
    """Test numbers_to_letter for [4, 5] which should be 'u'."""
    result = cipher.numbers_to_letter(4, 5)
    assert result == "u"

def test_numbers_to_letter_boundary_case_z(cipher):
    """Test numbers_to_letter for [5, 5] which should be 'z'."""
    result = cipher.numbers_to_letter(5, 5)
    assert result == "z"

def test_encode_standard_message(cipher):
    """Test encode with a standard lowercase message."""
    # Known correct value: BifidCipher().encode('testmessage') == '

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import BifidCipher

def test_letter_to_numbers_invalid_letter():
    """
    FIX: This test was failing previously. The original implementation uses np.where.
    If the letter is not found, np.where returns empty arrays, and np.concatenate
    will result in an empty array, which might cause issues if not handled,
    or return an array of shape (0,). We test what happens when an invalid letter is passed.
    Based on the source code, if the letter is not found, index1 and index2 will be empty arrays,
    and indexes will be an empty array.
    """
    cipher = BifidCipher()
    # 'z' is valid, let's test a character definitely not in the square, like '!'
    result = cipher.letter_to_numbers('!')
    # Expecting an empty numpy array if the letter is not found, as np.where returns empty arrays.
    assert result.size == 0

def test_numbers_to_letter_boundary_case_z():
    """
    FIX: This test was incomplete in the previous run. We test the boundary case for 'z'
    to ensure it maps correctly based on the square structure. 'z' is at index [4, 5] (1-based).
    """
    cipher = BifidCipher()
    # 'z' is at SQUARE[4, 4] (0-indexed) -> index1=5, index2=5
    assert cipher.numbers_to_letter(5, 5) == "z"

def test_encode_standard_message():
    """
    Tests the standard encoding case provided in the doctests.
    """
    cipher = BifidCipher()
    assert cipher.encode('testmessage') == 'qtltbdxrxlk'

def test_encode_case_insensitivity():
    """
    Tests that the encoding is case-insensitive, as per the doctest.
    """
    cipher = BifidCipher()
    assert cipher.encode('Test Message') == 'qtltbdxrxlk'

def test_encode_j_to_i_replacement():
    """
    Tests the specific replacement rule: 'j' is replaced by 'i' before encoding.
    This tests the logic inside encode() that handles 'j'.
    """
    cipher = BifidCipher()
    # 'test j' should encode the same as 'test i'
    assert cipher.encode('test j') == cipher.encode('test i')

def test_decode_standard_message():
    """
    Tests the standard decoding case provided in the doctests.
    """
    cipher = BifidCipher()
    assert cipher.decode('qtltbdxrxlk') == 'testmessage'

# --- Coverage Tests for internal logic branches ---

def test_letter_to_numbers_branch_check_a():
    """
    Coverage: Test the branch where letter is found (e.g., 'a').
    This ensures the logic path for finding indices and concatenating +1 is hit.
    """
    cipher = BifidCipher()
    result = cipher.letter_to_numbers('a')
    assert np.array_equal(result, np.array([1, 1]))

def test_letter_to_numbers_branch_check_u():
    """
    Coverage: Test the branch where letter is found (e.g., 'u').
    This ensures the logic path for finding indices and concatenating +1 is hit.
    """
    cipher = BifidCipher()
    result = cipher.letter_to_numbers('u')
    assert np.array_equal(result, np.array([4, 5]))

def test_numbers_to_letter_branch_check_1_1():
    """
    Coverage: Test the branch where index1=1, index2=1 (e.g., 'a').
    This ensures the logic path for accessing SQUARE[0, 0] is hit.
    """
    cipher = BifidCipher()
    assert cipher.numbers_to_letter(1, 1) == "a"

def test_numbers_to_letter_branch_check_4_5():
    """
    Coverage: Test the branch where index1=4, index2=5 (e.g., 'u').
    This ensures the logic path for accessing SQUARE[3, 4] is hit.
    """
    cipher = BifidCipher()
    assert cipher.numbers_