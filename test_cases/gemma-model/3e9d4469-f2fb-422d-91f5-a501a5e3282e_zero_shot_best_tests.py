from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import decrypt_caesar_with_chi_squared

def test_decrypt_caesar_with_chi_squared_doctest_long_message():
    """
    Tests the function against the long message doctest example, ensuring correct
    decryption, shift, and chi-squared value.
    """
    ciphertext = 'dof pz aol jhlzhy jpwoly zv wvwbshy? pa pz avv lhzf av jyhjr!'
    expected = (7, 3129.228005747531, 'why is the caesar cipher so popular? it is too easy to crack!')
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_short_string_no_options():
    """
    Tests the function against the short string doctest example, using default
    settings (no alphabet, no frequencies, case_sensitive=False).
    """
    ciphertext = 'crybd cdbsxq'
    expected = (10, 233.35343938980898, 'short string')
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_case_sensitive_true():
    """
    Tests the function when case_sensitive is True, ensuring correct handling
    of case during decryption and frequency calculation.
    """
    ciphertext = 'Crybd Cdbsxq'
    expected = (10, 233.35343938980898, 'Short String')
    result = decrypt_caesar_with_chi_squared(ciphertext, case_sensitive=True)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_empty_cipher_alphabet():
    """
    Tests the case where cipher_alphabet is provided but is empty, ensuring
    it defaults to the standard lowercase alphabet.
    """
    # If cipher_alphabet is [], it should default to [chr(i) for i in range(97, 123)]
    ciphertext = 'abc'
    # Decrypting 'abc' with shift 0 should yield 'abc' if alphabet is standard a-z
    # Since the logic relies on alphabet_letters.index(letter.lower()), we test a known shift.
    # For a shift of 1, 'abc' -> 'bcd'
    expected_shift = 1
    expected_decoded = 'bcd'
    
    # We expect the function to use the default alphabet if cipher_alphabet is empty list
    result = decrypt_caesar_with_chi_squared(ciphertext, cipher_alphabet=[])
    
    # Since the function uses the default alphabet if cipher_alphabet is None or empty list,
    # we check if it behaves like a standard Caesar cipher decryption.
    # For 'abc' with shift 1, the result should be 'bcd' (assuming standard a-z alphabet)
    assert result[0] == expected_shift
    assert result[2] == expected_decoded


def test_decrypt_caesar_with_chi_squared_empty_ciphertext():
    """
    Tests the edge case where the input ciphertext is an empty string.
    The result should be a decoded empty string and a chi-squared value of 0.0.
    """
    ciphertext = ""
    # When ciphertext is empty, decrypted_with_shift will be empty, chi_squared_statistic will be 0.0
    expected = (0, 0.0, "")
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_custom_alphabet_and_frequencies():
    """
    Tests the path where custom cipher_alphabet and frequencies_dict are provided.
    This covers the path that previously failed (test_decrypt_caesar_with_chi_squared_with_custom_alphabet).
    """
    # Setup a simple scenario: Alphabet is 'ABC', Frequencies are arbitrary
    custom_alphabet = ['A', 'B', 'C']
    # Frequencies must cover the letters present in the decrypted text.
    # Since the decryption logic relies on alphabet_letters.index(letter.lower()),
    # we must ensure the ciphertext characters map to indices in custom_alphabet.
    # Let's use a