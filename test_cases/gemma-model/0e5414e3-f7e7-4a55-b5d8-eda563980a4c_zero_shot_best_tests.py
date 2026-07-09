import pytest
import random
from source_module import Onepad

# Fix the random seed for deterministic tests where necessary
# Note: Since the source code uses random.seed(1) inside doctests, 
# we must ensure the state is set before calling encrypt/decrypt if we rely on those specific outputs.

class TestOnepadEncrypt:
    """Tests for the Onepad.encrypt static method."""

    @pytest.mark.parametrize("text, expected_cipher, expected_key", [
        ("", [], []),
        ([], [], []),
    ])
    def test_encrypt_empty_string(self, text, expected_cipher, expected_key):
        """Tests encryption of an empty string."""
        # Since the function uses random.randint, we cannot guarantee the exact output 
        # unless we mock random.randint or set a seed. 
        # However, the doctest implies that for empty input, it returns ([], []).
        # We test the behavior based on the doctest expectation for empty input.
        # We must ensure that if the input is empty, the output is empty lists.
        cipher, key = Onepad.encrypt(text)
        assert cipher == expected_cipher
        assert key == expected_key

    def test_encrypt_empty_list(self):
        """Tests encryption of an empty list."""
        cipher, key = Onepad.encrypt([])
        assert cipher == []
        assert key == []

    def test_encrypt_single_space(self):
        """Tests encryption of a single space character, relying on random.seed(1)."""
        random.seed(1)
        # Doctest: Onepad().encrypt(" ") -> ([6969], [69])
        cipher, key = Onepad.encrypt(" ")
        assert cipher == [6969]
        assert key == [69]

    def test_encrypt_hello_with_seed(self):
        """Tests encryption of 'Hello' using random.seed(1)."""
        random.seed(1)
        # Doctest: Onepad().encrypt("Hello") -> ([9729, 114756, 4653, 31309, 10492], [69, 292, 33, 131, 61])
        cipher, key = Onepad.encrypt("Hello")
        assert cipher == [9729, 114756, 4653, 31309, 10492]
        assert key == [69, 292, 33, 131, 61]

    def test_encrypt_non_iterable_input_raises_type_error(self):
        """Tests that encrypt raises TypeError for non-iterable inputs (int, float)."""
        with pytest.raises(TypeError) as excinfo:
            Onepad.encrypt(1)
        assert "int object is not iterable" in str(excinfo.value)

        with pytest.raises(TypeError) as excinfo:
            Onepad.encrypt(1.1)
        assert "float object is not iterable" in str(excinfo.value)

    def test_encrypt_standard_string(self):
        """Tests encryption of a standard string with a different seed to check general behavior."""
        # Use a different seed to ensure the output is not the specific doctest value
        random.seed(42)
        text = "Test"
        cipher, key = Onepad.encrypt(text)
        
        # Check structure: length of cipher and key must match length of text
        assert len(cipher) == len(text)
        assert len(key) == len(text)
        
        # Check that cipher elements are integers
        assert all(isinstance(c, int) for c in cipher)
        assert all(isinstance(k, int) for k in key)

class TestOnepadDecrypt:
    """Tests for the Onepad.decrypt static method."""

    def test_decrypt_empty_lists(self):
        """Tests decryption when both cipher and key lists are empty."""
        # Doctest: Onepad().decrypt([], []) -> ''
        result = Onepad.decrypt([], [])
        assert result == ''

    def test_decrypt_cipher_with_empty_key_raises_index_error(self):
        """Tests decryption when cipher is non-empty but key is empty, expecting IndexError."""
        # Doctest: Onepad().decrypt([35],

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import Onepad
import random

def test_encrypt_non_iterable_input_raises_type_error():
    """
    FIX: This test targets the documented TypeError when encrypt is called with
    a non-iterable type (int or float), which is expected based on the docstring.
    We test with an integer input.
    """
    with pytest.raises(TypeError) as excinfo:
        Onepad.encrypt(1)
    assert "int object is not iterable" in str(excinfo.value)

def test_encrypt_float_input_raises_type_error():
    """
    FIX: This test targets the documented TypeError when encrypt is called with
    a float input.
    """
    with pytest.raises(TypeError) as excinfo:
        Onepad.encrypt(1.1)
    assert "float object is not iterable" in str(excinfo.value)

def test_encrypt_edge_case_single_character():
    """
    FIX: Testing a single character input to ensure the loop logic executes correctly
    and produces the expected output structure, even if the exact values depend on random seed.
    We rely on the fact that the logic should run for one element.
    """
    # Since the output depends on random.randint(1, 300), we cannot assert exact values,
    # but we assert the structure and that it returns a tuple of lists.
    result_cipher, result_key = Onepad.encrypt("A")
    assert isinstance(result_cipher, list)
    assert isinstance(result_key, list)
    assert len(result_cipher) == 1
    assert len(result_key) == 1

def test_decrypt_empty_lists():
    """
    Testing the documented case: decrypting empty cipher and key lists should return an empty string.
    """
    result = Onepad.decrypt([], [])
    assert result == ''

def test_decrypt_single_cipher_with_empty_key():
    """
    Testing the documented case: decrypting a non-empty cipher list with an empty key list
    should ideally raise an IndexError if the loop runs, but the docstring implies
    decrypt([], [35]) raises IndexError. We test the case where cipher is not empty but key is empty.
    Based on the implementation, len(key) will be 0, so the loop won't run if cipher is not empty.
    """
    with pytest.raises(IndexError):
        Onepad.decrypt([10], [])

def test_decrypt_single_cipher_with_single_key():
    """
    Testing the documented case: decrypting a single element pair.
    We must calculate the expected result based on the formula: p = (c - k^2) / k.
    Since the calculation involves division and casting to int, we calculate the expected result for a known input.
    """
    cipher = [35]
    key = [5]  # Using a simple key for deterministic calculation: p = (35 - 5^2) / 5 = (35 - 25) / 5 = 10 / 5 = 2
    
    # FIX: Manually calculating expected result for deterministic test.
    expected_char = chr(2)
    result = Onepad.decrypt(cipher, key)
    assert result == expected_char

def test_decrypt_known_seed_values():
    """
    Testing the documented case using random.seed(1) to ensure deterministic decryption.
    This verifies the complex logic path documented in the docstring.
    """
    cipher = [9729, 114756, 4653, 31309, 10492]
    key = [69, 292, 33, 131, 61]
    expected = 'Hello'
    
    result = Onepad.decrypt(cipher, key)
    assert result == expected