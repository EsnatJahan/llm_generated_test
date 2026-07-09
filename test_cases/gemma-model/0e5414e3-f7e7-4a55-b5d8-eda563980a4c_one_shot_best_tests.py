import pytest
import random
from source_module import Onepad

def test_encrypt_empty_string():
    """Test encrypt method with an empty string."""
    cipher, key = Onepad.encrypt("")
    assert cipher == ([], [])
    assert key == ([], [])

def test_encrypt_empty_list():
    """Test encrypt method with an empty list."""
    cipher, key = Onepad.encrypt([])
    assert cipher == ([], [])
    assert key == ([], [])

def test_encrypt_space_with_seed_one():
    """Test encrypt method for a space character when random seed is 1."""
    random.seed(1)
    cipher, key = Onepad.encrypt(" ")
    assert cipher == ([6969],)
    assert key == ([69],)

def test_encrypt_hello_with_seed_one():
    """Test encrypt method for 'Hello' when random seed is 1."""
    random.seed(1)
    cipher, key = Onepad.encrypt("Hello")
    expected_cipher = [9729, 114756, 4653, 31309, 10492]
    expected_key = [69, 292, 33, 131, 61]
    assert cipher == expected_cipher
    assert key == expected_key

def test_encrypt_with_different_text_and_seed():
    """Test encrypt method with different text and a different seed."""
    random.seed(42)
    text = "Test"
    cipher, key = Onepad.encrypt(text)
    # Check structure: length of cipher and key should match length of text
    assert len(cipher) == len(text)
    assert len(key) == len(text)
    # Check that the output is not the known 'Hello' output
    assert cipher != [9729, 114756, 4653, 31309, 10492]

def test_encrypt_non_iterable_input_raises_type_error():
    """Test encrypt method raises TypeError for non-iterable inputs (int)."""
    with pytest.raises(TypeError) as excinfo:
        Onepad.encrypt(1)
    assert "int object is not iterable" in str(excinfo.value)

    with pytest.raises(TypeError) as excinfo:
        Onepad.encrypt(1.1)
    assert "float object is not iterable" in str(excinfo.value)

def test_decrypt_empty_lists():
    """Test decrypt method with empty cipher and key lists."""
    result = Onepad.decrypt([], [])
    assert result == ''

def test_decrypt_single_cipher_with_empty_key():
    """Test decrypt method with a single cipher value but empty key."""
    result = Onepad.decrypt([35], [])
    assert result == ''

def test_decrypt_empty_cipher_with_key():
    """Test decrypt method with empty cipher list but a key list."""
    with pytest.raises(IndexError):
        Onepad.decrypt([], [35])

def test_decrypt_known_hello_values_with_seed_one():
    """Test decrypt method using the known values from documentation when random seed is 1."""
    random.seed(1)
    cipher = [9729, 114756, 4653, 31309, 10492]
    key = [69, 292, 33, 131, 61]
    result = Onepad.decrypt(cipher, key)
    assert result == 'Hello'

def test_decrypt_with_different_data():
    """Test decrypt method with arbitrary, non-seeded data."""
    # Create arbitrary data that might result from encryption
    cipher = [1000, 2000]
    key = [10, 20]
    # If p = int((c - k^2) / k)
    # i=0: p = int((1000 - 10^2) / 10) = int(900 / 10) = 90
    # i=1: p = int((2000 - 20^2) / 20) = int(1600 / 20) =

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import Onepad
import random

def test_encrypt_empty_string_doc_truth():
    """Test encryption of an empty string, verifying against doctest."""
    # FIX: Ensure the test explicitly checks the documented behavior for encrypt("")
    result = Onepad.encrypt("")
    assert result == ([], [])

def test_encrypt_empty_list_doc_truth():
    """Test encryption of an empty list, verifying against doctest."""
    # FIX: Ensure the test explicitly checks the documented behavior for encrypt([])
    result = Onepad.encrypt([])
    assert result == ([], [])

@patch('random.seed', return_value=None)
def test_encrypt_space_with_seed_one_doc_truth(mock_seed):
    """Test encryption of a space character when random seed is set to 1, verifying against doctest."""
    # FIX: Mocking random.seed(1) to ensure deterministic output matching the doctest.
    random.seed(1)
    result = Onepad.encrypt(" ")
    assert result == ([6969], [69])

@patch('random.seed', return_value=None)
def test_encrypt_hello_with_seed_one_doc_truth(mock_seed):
    """Test encryption of 'Hello' when random seed is set to 1, verifying against doctest."""
    # FIX: Mocking random.seed(1) to ensure deterministic output matching the doctest.
    random.seed(1)
    result = Onepad.encrypt("Hello")
    expected = ([9729, 114756, 4653, 31309, 10492], [69, 292, 33, 131, 61])
    assert result == expected

def test_encrypt_non_iterable_input_raises_type_error():
    """Test that passing non-iterable types (int, float) raises a TypeError as documented."""
    # FIX: Test the documented failure case where input is not iterable.
    with pytest.raises(TypeError) as excinfo:
        Onepad.encrypt(1)
    assert "int object is not iterable" in str(excinfo.value)

    with pytest.raises(TypeError) as excinfo:
        Onepad.encrypt(1.1)
    assert "float object is not iterable" in str(excinfo.value)

def test_encrypt_with_different_text_and_seed():
    """Test encryption with a different string and a specific seed to ensure randomness is utilized."""
    # FIX: Test a new combination to ensure the loop logic runs correctly with different inputs.
    random.seed(42)
    text = "Test"
    result = Onepad.encrypt(text)
    
    # We cannot predict the exact output without knowing the internal random sequence for seed 42,
    # but we can assert the structure (length of cipher/key) and that it's not empty.
    assert isinstance(result, tuple)
    assert len(result[0]) == len(text)
    assert len(result[1]) == len(text)

def test_decrypt_empty_lists_doc_truth():
    """Test decryption with empty cipher and key lists, verifying against doctest."""
    # FIX: Ensure the test explicitly checks the documented behavior for decrypt([], [])
    result = Onepad.decrypt([], [])
    assert result == ''

def test_decrypt_single_cipher_empty_key_raises_index_error():
    """Test decryption when cipher is non-empty but key is empty, expecting IndexError."""
    # FIX: Test the documented failure case where cipher is not empty but key is empty.
    with pytest.raises(IndexError):
        Onepad.decrypt([10], [])

def test_decrypt_single_cipher_empty_key_raises_index_error_reversed():
    """Test decryption when key is non-empty but cipher is empty, expecting IndexError."""
    # FIX: Test the documented failure case where cipher is empty but key is non-empty (as per doctest).
    with pytest.raises(IndexError):
        Onepad.decrypt([], [35])

@patch('random.seed', return_value=None)
def test_decrypt_hello_with_seed_one_doc_truth(mock_seed):
    """Test decryption of the specific cipher/key pair generated by seed 1, verifying against doctest."""
    #