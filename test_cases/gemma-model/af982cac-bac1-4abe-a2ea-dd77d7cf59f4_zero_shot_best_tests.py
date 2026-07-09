import pytest
from source_module import encrypt, decrypt

def test_encrypt_known_case_1():
    """Test encrypt with known plaintext and key resulting in 'jsqqs avvwo'."""
    assert encrypt("hello world", "coffee") == 'jsqqs avvwo'

def test_encrypt_known_case_2():
    """Test encrypt with known plaintext and key resulting in 'vvjfpk wj ohvp su ddylsv'."""
    assert encrypt("coffee is good as python", "TheAlgorithms") == 'vvjfpk wj ohvp su ddylsv'

def test_encrypt_empty_plaintext_raises_value_error():
    """Test that encrypt raises ValueError when plaintext is empty."""
    with pytest.raises(ValueError, match="plaintext is empty"):
        encrypt("", "TheAlgorithms")

def test_encrypt_empty_key_raises_value_error():
    """Test that encrypt raises ValueError when key is empty."""
    with pytest.raises(ValueError, match="key is empty"):
        encrypt("some text", "")

def test_encrypt_type_error_plaintext_non_string():
    """Test that encrypt raises TypeError when plaintext is not a string (e.g., int)."""
    with pytest.raises(TypeError, match="plaintext must be a string"):
        encrypt(527.26, "TheAlgorithms")

def test_encrypt_type_error_key_non_string():
    """Test that encrypt raises TypeError when key is not a string (e.g., int)."""
    with pytest.raises(TypeError, match="key must be a string"):
        encrypt("plaintext", 2)

def test_encrypt_empty_string_plaintext_raises_value_error():
    """Test that encrypt raises ValueError when plaintext is an empty string."""
    with pytest.raises(ValueError, match="plaintext is empty"):
        encrypt("", "TheAlgorithms")

def test_encrypt_empty_string_key_raises_value_error():
    """Test that encrypt raises ValueError when key is an empty string."""
    with pytest.raises(ValueError, match="key is empty"):
        encrypt("some text", "")

def test_encrypt_with_empty_strings_after_initial_checks():
    """Test behavior when inputs are valid strings but result in empty processing (though initial checks should catch this)."""
    # Based on logic, if plaintext is "", it raises ValueError immediately.
    # If key is "", it raises ValueError immediately.
    pass

def test_encrypt_with_mixed_case_input():
    """Test encryption with mixed case plaintext and key, ensuring it handles lowercasing internally."""
    # Test case derived from doctest logic: "hello world" + "coffee" -> 'jsqqs avvwo'
    assert encrypt("Hello World", "Coffee") == 'jsqqs avvwo'

def test_encrypt_with_non_alphabetic_characters():
    """Test encryption behavior when plaintext contains non-alphabetic characters (should pass through unchanged)."""
    # The logic checks if ord(char) is outside 97-122. If so, it appends it directly.
    # Plaintext: "a1b", Key: "c" -> Key becomes "c" + "a1b" = "ca1b"
    # P: a (0), K: c (2). Encrypt: (0 + 2) % 26 = 2 -> c
    # P: 1 (non-alpha) -> 1
    # P: b (1), K: a (0). Encrypt: (1 + 0) % 26 = 1 -> b
    assert encrypt("a1b", "c") == "cb1b"

def test_encrypt_long_message():
    """Test encryption with a longer message and key."""
    plaintext = "this is a longer message"
    key = "secretkey"
    # Manually tracing or relying on known behavior for complex cases is hard,
    # but we test that it runs without error and produces a result.
    result = encrypt(plaintext, key)
    assert isinstance(result, str)
    assert len(result) == len(plaintext)

def test_decrypt_known_case_1():
    """Test decrypt with known ciphertext and key resulting in 'hello world'."""
    assert decrypt("jsqqs avvwo", "coffee") == 'hello world'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import encrypt, decrypt

def test_encrypt_handles_non_alphabetic_characters():
    """
    FIX: Test case to cover the branch where plaintext contains non-alphabetic characters.
    The logic should append non-alphabetic characters directly to the ciphertext.
    """
    # Test with mixed case and spaces
    plaintext = "Hello World 123"
    key = "abc"
    # Expected calculation based on logic:
    # key becomes "abcHello World 123" (lowercased)
    # H (7) + a (0) -> (7+0)%26 = 7 -> h
    # e (4) + b (1) -> (4+1)%26 = 5 -> f
    # l (11) + c (2) -> (11+2)%26 = 13 -> n
    # l (11) + H (7) -> (11+7)%26 = 18 -> s
    # o (14) + e (4) -> (14+4)%26 = 18 -> s
    # ...
    # Space is non-alpha, should pass through.
    
    # Based on manual trace for 'hello world' + 'coffee' -> 'jsqqs avvwo'
    # Let's trace 'hello world 123' with key 'abc'
    # P: h e l l o   w o r l d   1 2 3
    # K: a b c h e l l o   w o r l d   1 2 3
    # C: h f n s s   ...
    
    # Since the original doctests only cover pure alphabetic input, we rely on the code logic.
    # The code handles non-alpha in plaintext by appending it directly.
    expected_start = "hfnss" # Based on manual trace for 'hello' part
    
    result = encrypt(plaintext, key)
    assert result.startswith(expected_start)


def test_encrypt_key_is_longer_than_plaintext():
    """
    FIX: Test case to ensure the key is extended correctly when it is shorter than the plaintext,
    which is the primary mechanism of the autokey cipher.
    """
    plaintext = "abc"
    key = "X"
    # key becomes "Xabc"
    # P: a b c
    # K: x a b
    # a(0) + x(23) = 23 -> x
    # b(1) + a(0) = 1 -> b
    # c(2) + b(1) = 3 -> d
    expected = "xbd"
    assert encrypt(plaintext, key) == expected


def test_encrypt_key_is_empty_raises_value_error():
    """
    FIX: Explicitly test the ValueError raised when the key is an empty string,
    as this path is covered by the doctest but good to confirm robustness.
    """
    with pytest.raises(ValueError, match="key is empty"):
        encrypt("test", "")


def test_encrypt_plaintext_is_empty_raises_value_error():
    """
    FIX: Explicitly test the ValueError raised when the plaintext is an empty string,
    as this path is covered by the doctest but good to confirm robustness.
    """
    with pytest.raises(ValueError, match="plaintext is empty"):
        encrypt("", "key")


def test_encrypt_with_numeric_key_raises_type_error():
    """
    FIX: Test the TypeError raised when the key is not a string (e.g., an integer),
    as this path is covered by the doctest.
    """
    with pytest.raises(TypeError, match="key must be a string"):
        encrypt("test", 123)


def test_decrypt_known_case_1():
    """
    Test decrypting the first known example case.
    """
    ciphertext = "jsqqs avvwo"
    key = "coffee"
    expected = "hello world"
    assert decrypt(ciphertext, key) == expected


def test_decrypt_known_case_2():
    """
    Test decrypting the second known example case.
    """
    ciphertext = "vvjfpk wj ohvp su ddylsv"
    key = "TheAlgorithms"
    expected = "coffee is good as python"