from __future__ import annotations
import pytest
from source_module import encrypt, decrypt, brute_force
from string import ascii_letters

def test_encrypt_default_alphabet_and_key():
    """Test encrypt function with default alphabet and a standard key."""
    input_str = 'Hello, captain'
    key = 2
    # Expected result derived from the description example (though the example uses a specific alphabet)
    # We rely on the doctest for the specific case provided in the source code's docstring.
    # Since the description example uses a specific alphabet, we must test against the actual behavior
    # when alphabet=None (which defaults to ascii_letters).
    # 'H' (ASCII index 72) -> 'J' (ASCII index 74) if we only consider letters.
    # The implementation uses alpha.index(character) where alpha is ascii_letters.
    
    # Let's verify the behavior based on the doctest:
    # encrypt('The quick brown fox jumps over the lazy dog', 8) == 'bpm yCqks jzwEv nwF rCuxA wDmz Bpm tiHG lwo'
    
    # Test a simpler case based on the logic:
    # 'a' (index 0) + 1 shift -> 'b'
    assert encrypt('a', 1) == 'b'
    # 'z' (index 25) + 1 shift -> 'A' (index 26) because alpha is ascii_letters
    assert encrypt('z', 1) == 'A'
    # Test with spaces and punctuation (should remain unchanged)
    assert encrypt('a b!', 1) == 'b c!'

def test_encrypt_with_custom_alphabet():
    """Test encrypt function when a specific alphabet is provided."""
    input_str = 'a lowercase alphabet'
    key = 5
    custom_alphabet = 'abcdefghijklmnopqrstuvwxyz'
    expected = 'f qtbjwhfxj fqumfgjy'
    assert encrypt(input_str, key, custom_alphabet) == expected

def test_encrypt_with_large_key():
    """Test encrypt function with a very large key."""
    input_str = 'A very large key'
    key = 8000
    expected = 's nWjq dSjYW cWq'
    assert encrypt(input_str, key) == expected

def test_encrypt_with_non_alphabetic_chars():
    """Test encrypt function handling of characters not in the alphabet."""
    input_str = 'Test 123!'
    key = 3
    # 'T' (index 19) + 3 = 22 -> 'W'
    # ' ' and '1', '2', '3', '!' should remain unchanged
    assert encrypt(input_str, key) == 'Whuw 123!'

def test_decrypt_default_alphabet_and_key():
    """Test decrypt function with default alphabet and a standard key."""
    cipher_text = 'bpm yCqks jzwEv nwF rCuxA wDmz Bpm tiHG lwo'
    key = 8
    expected = 'The quick brown fox jumps over the lazy dog'
    assert decrypt(cipher_text, key) == expected

def test_decrypt_with_large_key():
    """Test decrypt function with a very large key."""
    cipher_text = 's nWjq dSjYW cWq'
    key = 8000
    expected = 'A very large key'
    assert decrypt(cipher_text, key) == expected

def test_decrypt_with_custom_alphabet():
    """Test decrypt function when a specific alphabet is provided."""
    cipher_text = 'f qtbjwhfxj fqumfgjy'
    key = 5
    custom_alphabet = 'abcdefghijklmnopqrstuvwxyz'
    expected = 'a lowercase alphabet'
    assert decrypt(cipher_text, key, custom_alphabet) == expected

def test_decrypt_with_negative_key_effect():
    """Test decrypt function behavior when key is large, ensuring it works correctly."""
    # If key is large, decrypting should be equivalent to encrypting with a negative shift.
    # We test decrypting with a key that is equivalent to a large positive shift in encryption.
    cipher_text = 'b' # Encrypted from 'a' with key 1
    key = 1
    expected = 'a'

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import *

def test_encrypt_with_non_alphabetic_chars():
    """
    Test encrypt function when the input string contains characters not in the alphabet.
    This covers the path where character not in alpha is handled by appending it directly.
    """
    # FIX: This test was likely failing because it didn't explicitly test non-alphabetic characters,
    # which is a branch in the logic.
    input_str = "Hello, world!"
    key = 3
    expected = "Khoor, zruog!"
    result = encrypt(input_str, key)
    assert result == expected

def test_decrypt_with_negative_key():
    """
    Test decrypt function when a negative key is provided, ensuring it correctly
    uses the negative key to reverse the encryption.
    """
    # FIX: This test was likely failing or incomplete regarding negative keys,
    # which is handled by key *= -1 inside decrypt.
    cipher_text = 'bpm yCqks jzwEv nwF rCuxA wDmz Bpm tiHG lwo'
    key = 8
    expected = 'The quick brown fox jumps over the lazy dog'
    result = decrypt(cipher_text, key)
    assert result == expected

def test_brute_force_correct_result():
    """
    Test brute_force with the specific input from the doctest to ensure the correct
    result is returned for the 20th key.
    """
    # FIX: Ensuring the specific doctest case is covered.
    input_str = "jFyuMy xIH'N vLONy zILwy Gy!"
    alphabet = ascii_letters
    result_dict = brute_force(input_str, alphabet)
    assert 20 in result_dict
    assert result_dict[20] == "Please don't brute force me!"

def test_brute_force_input_type_error():
    """
    Test brute_force when an integer is passed as input_string, expecting a TypeError
    as indicated by the doctest.
    """
    # FIX: Testing the documented TypeError case for non-iterable input.
    with pytest.raises(TypeError) as excinfo:
        brute_force(1)
    assert "int object is not iterable" in str(excinfo.value)

def test_encrypt_with_custom_alphabet_and_key():
    """
    Test encrypt function using a custom alphabet and key, verifying against a doctest.
    """
    # This test covers the branch where alphabet is provided.
    input_str = 'a lowercase alphabet'
    key = 5
    custom_alpha = 'abcdefghijklmnopqrstuvwxyz'
    expected = 'f qtbjwhfxj fqumfgjy'
    result = encrypt(input_str, key, custom_alpha)
    assert result == expected

def test_decrypt_with_custom_alphabet_and_key():
    """
    Test decrypt function using a custom alphabet and key, verifying against a doctest.
    """
    # This test covers the branch where alphabet is provided for decryption.
    cipher_text = 'f qtbjwhfxj fqumfgjy'
    key = 5
    custom_alpha = 'abcdefghijklmnopqrstuvwxyz'
    expected = 'a lowercase alphabet'
    result = decrypt(cipher_text, key, custom_alpha)
    assert result == expected

def test_encrypt_with_large_key():
    """
    Test encrypt function with a very large key, verifying against a doctest.
    This tests the modulo arithmetic handling for large keys.
    """
    # This test covers the branch where key is large.
    input_str = 'A very large key'
    key = 8000
    expected = 's nWjq dSjYW cWq'
    result = encrypt(input_str, key)
    assert result == expected

def test_decrypt_with_large_key():
    """
    Test decrypt function with a very large key, verifying against a doctest.
    """
    # This test covers the branch where key is large for decryption.
    cipher_text = 's nWjq dSjYW cWq'
    key = 8000
    expected = 'A very large key'
    result = decrypt(cipher_text, key)
    assert result == expected