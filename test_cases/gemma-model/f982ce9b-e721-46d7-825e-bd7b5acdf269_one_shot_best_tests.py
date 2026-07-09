from __future__ import annotations
import pytest
from source_module import encrypt, decrypt, brute_force
from string import ascii_letters

def test_encrypt_default_alphabet_and_key():
    """Test encryption using default alphabet (ascii_letters) and a standard key."""
    input_str = 'Hello, captain'
    key = 2
    # Expected result derived from description: 'Jgnnq, ecrvckp' (Note: The description example uses mixed case handling)
    # Let's verify against the doctest logic which uses ascii_letters by default.
    # The doctest example uses 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    # We will test with the default behavior first.
    expected = 'Jgnnq, ecrvckp'
    assert encrypt(input_str, key) == expected

def test_encrypt_large_key():
    """Test encryption with a very large key, checking wrap-around behavior."""
    input_str = 'A very large key'
    key = 8000
    expected = 's nWjq dSjYW cWq'
    assert encrypt(input_str, key) == expected

def test_encrypt_specific_alphabet():
    """Test encryption using a specific lowercase alphabet."""
    input_str = 'a lowercase alphabet'
    key = 5
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    expected = 'f qtbjwhfxj fqumfgjy'
    assert encrypt(input_str, key, alphabet) == expected

def test_encrypt_with_non_alphabetic_characters():
    """Test encryption where the input contains punctuation and spaces."""
    input_str = 'Hello, world!'
    key = 3
    # 'H' -> 'K', 'e' -> 'h', ',', ' ' -> ',', 'w' -> 'z', 'o' -> 'r', 'r' -> 'u', 'l' -> 'o', 'd' -> 'g', '!' -> '!'
    # Based on default ascii_letters:
    # H(7) + 3 = K(10)
    # e(4) + 3 = h(7)
    # l(11) + 3 = o(13)
    # l(11) + 3 = o(13)
    # o(14) + 3 = r(17)
    # , -> ,
    # ' ' -> ' '
    # w(22) + 3 = z(25)
    # o(14) + 3 = r(17)
    # r(17) + 3 = u(20)
    # l(11) + 3 = o(13)
    # d(3) + 3 = g(6)
    # ! -> !
    expected = 'Khoor, zruog!'
    assert encrypt(input_str, key) == expected

def test_decrypt_standard_case():
    """Test decryption using the default alphabet and key."""
    cipher_text = 'Jgnnq, ecrvckp'
    key = 8
    expected = 'The quick brown fox jumps over the lazy dog'
    assert decrypt(cipher_text, key) == expected

def test_decrypt_large_key_case():
    """Test decryption using a large key."""
    cipher_text = 's nWjq dSjYW cWq'
    key = 8000
    expected = 'A very large key'
    assert decrypt(cipher_text, key) == expected

def test_decrypt_specific_alphabet_case():
    """Test decryption using a specific lowercase alphabet."""
    cipher_text = 'f qtbjwhfxj fqumfgjy'
    key = 5
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    expected = 'a lowercase alphabet'
    assert decrypt(cipher_text, key, alphabet) == expected

def test_decrypt_with_non_alphabetic_characters():
    """Test decryption where the input contains punctuation and spaces."""
    # If encrypt('Hello, world!', 3) -> 'Khoor, zruog!'
    cipher_text = 'Khoor, zruog!'
    key = 3
    expected = 'Hello, world!'
    assert decrypt(cipher_text, key) == expected

def test_decrypt_wraparound_boundary():
    """Test decryption where shifting backwards wraps around from the start of the alphabet."""
    # If 'a' (index 0

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import *

def test_encrypt_with_non_alphabetic_characters():
    """
    Test encrypt function when the input string contains characters not in the alphabet.
    This covers the logic where non-alphabetic characters are appended unchanged.
    """
    # FIX: This test ensures the logic for handling non-alphabetic characters is covered.
    # We use a specific alphabet to test the logic path.
    input_str = "Hello, world!"
    key = 3
    custom_alpha = "abcdefghijklmnopqrstuvwxyz"
    # 'H' (index 7) + 3 = 10 -> 'k'
    # ',' and ' ' and '!' should remain unchanged.
    expected = "Khoor, zruog!"
    assert encrypt(input_str, key, custom_alpha) == expected

def test_decrypt_with_non_alphabetic_characters():
    """
    Test decrypt function when the input string contains characters not in the alphabet.
    This ensures that non-alphabetic characters are preserved during decryption.
    """
    # FIX: This test ensures the logic for handling non-alphabetic characters is covered in decrypt.
    input_str = "Khoor, zruog!"
    key = 3
    custom_alpha = "abcdefghijklmnopqrstuvwxyz"
    # Decrypting 'K' (index 10) with key 3 (decryption key is -3)
    # 10 - 3 = 7 -> 'h'
    expected = "Hello, world!"
    assert decrypt(input_str, key, custom_alpha) == expected

def test_brute_force_correct_result():
    """
    Test brute_force against the known doctest case to ensure correct decryption and dictionary structure.
    """
    # FIX: This test verifies the known behavior for the specific input string.
    input_str = "jFyuMy xIH'N vLONy zILwy Gy!"
    # We expect the result for key=20 to be "Please don't brute force me!"
    result_dict = brute_force(input_str)
    assert 20 in result_dict
    assert result_dict[20] == "Please don't brute force me!"

def test_brute_force_type_error_handling():
    """
    Test brute_force when an integer is passed, expecting the documented TypeError.
    This verifies the behavior for the documented error case.
    """
    # FIX: This test verifies the documented TypeError when input_string is not iterable.
    with pytest.raises(TypeError) as excinfo:
        brute_force(1)
    assert "int object is not iterable" in str(excinfo.value)

def test_encrypt_large_key_behavior():
    """
    Test encrypt function with a very large key, ensuring modulo arithmetic works correctly.
    This covers the path where key % len(alpha) results in a small shift.
    """
    # FIX: This test verifies the known behavior for large keys.
    input_str = 'A very large key'
    key = 8000
    expected = 's nWjq dSjYW cWq'
    assert encrypt(input_str, key) == expected

def test_decrypt_large_key_behavior():
    """
    Test decrypt function with a very large key, ensuring the negative key calculation works correctly.
    This covers the path where key * -1 is large and then modulo arithmetic is applied.
    """
    # FIX: This test verifies the known behavior for large keys.
    input_str = 's nWjq dSjYW cWq'
    key = 8000
    expected = 'A very large key'
    assert decrypt(input_str, key) == expected

def test_decrypt_specific_alphabet_behavior():
    """
    Test decrypt function when a specific alphabet is provided, ensuring correct decoding.
    This covers the path where alphabet is specified.
    """
    # FIX: This test verifies the known behavior for specific alphabet decryption.
    input_str = 'f qtbjwhfxj fqumfgjy'
    key = 5
    custom_alpha = 'abcdefghijklmnopqrstuvwxyz'
    expected = 'a lowercase alphabet'
    assert decrypt(input_str, key, custom_alpha) == expected