import pytest
from source_module import encrypt, decrypt

def test_encrypt_known_case_1():
    """Test encryption with known plaintext and key 'coffee'."""
    assert encrypt("hello world", "coffee") == 'jsqqs avvwo'

def test_encrypt_known_case_2():
    """Test encryption with known plaintext and key 'TheAlgorithms'."""
    assert encrypt("coffee is good as python", "TheAlgorithms") == 'vvjfpk wj ohvp su ddylsv'

def test_decrypt_known_case_1():
    """Test decryption of the result from test_encrypt_known_case_1."""
    assert decrypt('jsqqs avvwo', 'coffee') == 'hello world'

def test_decrypt_known_case_2():
    """Test decryption of the result from test_encrypt_known_case_2."""
    assert decrypt('vvjfpk wj ohvp su ddylsv', 'TheAlgorithms') == 'coffee is good as python'

def test_encrypt_empty_plaintext_raises_value_error():
    """Test that encrypt raises ValueError when plaintext is empty."""
    with pytest.raises(ValueError, match="plaintext is empty"):
        encrypt("", "TheAlgorithms")

def test_encrypt_empty_key_raises_value_error():
    """Test that encrypt raises ValueError when key is empty."""
    with pytest.raises(ValueError, match="key is empty"):
        encrypt("some text", "")

def test_encrypt_non_string_plaintext_raises_type_error():
    """Test that encrypt raises TypeError when plaintext is not a string (e.g., int)."""
    with pytest.raises(TypeError, match="plaintext must be a string"):
        encrypt(12345, "key")

def test_encrypt_non_string_key_raises_type_error():
    """Test that encrypt raises TypeError when key is not a string (e.g., int)."""
    with pytest.raises(TypeError, match="key must be a string"):
        encrypt("text", 123)

def test_encrypt_empty_string_plaintext_passes_if_key_is_valid_but_fails_due_to_value_error():
    """
    Based on doctest: encrypt("", "TheAlgorithms") raises ValueError.
    This test confirms the behavior derived from the doctest.
    """
    with pytest.raises(ValueError, match="plaintext is empty"):
        encrypt("", "TheAlgorithms")

def test_decrypt_empty_ciphertext_raises_value_error():
    """Test that decrypt raises ValueError when ciphertext is empty."""
    with pytest.raises(ValueError, match="ciphertext is empty"):
        decrypt("", "TheAlgorithms")

def test_decrypt_empty_key_raises_value_error():
    """Test that decrypt raises ValueError when key is empty."""
    with pytest.raises(ValueError, match="key is empty"):
        decrypt("some ciphertext", "")

def test_decrypt_non_string_ciphertext_raises_type_error():
    """Test that decrypt raises TypeError when ciphertext is not a string (e.g., int)."""
    with pytest.raises(TypeError, match="ciphertext must be a string"):
        decrypt(12345, "key")

def test_decrypt_non_string_key_raises_type_error():
    """Test that decrypt raises TypeError when key is not a string (e.g., int)."""
    with pytest.raises(TypeError, match="key must be a string"):
        decrypt("text", 123)

def test_encrypt_with_mixed_case_input():
    """Test encryption where plaintext and key have mixed casing."""
    # Test case derived from logic: plaintext is lowercased, key is lowercased.
    # We test with mixed case input to ensure the internal lowercasing works.
    # Since the doctests use specific cases, we test a simple case that relies on the logic.
    # Test: encrypt("Hello World", "Coffee") -> 'jsqqs avvwo' (assuming logic handles case conversion)
    # The implementation converts both to lower case before processing.
    assert encrypt("Hello World", "Coffee") == 'jsqqs avvwo'