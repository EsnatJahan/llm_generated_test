from __future__ import annotations
import pytest
from source_module import decrypt_caesar_with_chi_squared

def test_decrypt_caesar_with_chi_squared_doctest_long_message():
    """
    Tests the function with the long message provided in the doctest.
    """
    ciphertext = 'dof pz aol jhlzhy jpwoly zv wvwbshy? pa pz avv lhzf av jyhjr!'
    expected = (7, 3129.228005747531, 'why is the caesar cipher so popular? it is too easy to crack!')
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_short_string_no_args():
    """
    Tests the function with a short ciphertext, relying on default English frequencies.
    Based on doctest: decrypt_caesar_with_chi_squared('crybd cdbsxq') -> (10, 233.35343938980898, 'short string')
    """
    ciphertext = 'crybd cdbsxq'
    expected = (10, 233.35343938980898, 'short string')
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_case_sensitive_true():
    """
    Tests the function when case sensitivity is True, matching the third doctest example.
    """
    ciphertext = 'Crybd Cdbsxq'
    expected = (10, 233.35343938980898, 'Short String')
    result = decrypt_caesar_with_chi_squared(ciphertext, case_sensitive=True)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_case_sensitive_false_default():
    """
    Tests the function when case sensitivity is False (default), ensuring input is lowercased internally.
    We use the short string example but ensure case doesn't matter.
    """
    ciphertext = 'Crybd Cdbsxq'
    # Since case_sensitive=False, it should behave like case_sensitive=False
    expected = (10, 233.35343938980898, 'short string')
    result = decrypt_caesar_with_chi_squared(ciphertext, case_sensitive=False)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_custom_alphabet():
    """
    Tests decryption using a custom cipher alphabet.
    We use a simple shift (e.g., shift 1) on 'hello' -> 'ifmmp' to verify logic flow,
    though the expected output depends heavily on the internal frequency calculation.
    We test with a known alphabet.
    """
    # Alphabet: 'abcdefghijklmnopqrstuvwxyz'
    cipher_alphabet = [chr(i) for i in range(97, 123)]
    ciphertext = 'ifmmp' # Encrypted with shift 1 from 'hello'
    
    # Since we are using the standard English frequencies, the result should be close to shift 1.
    # We rely on the function's internal logic to find the best shift.
    # For this specific input, the expected result is likely shift 1.
    result = decrypt_caesar_with_chi_squared(ciphertext, cipher_alphabet=cipher_alphabet)
    
    # We assert that the most likely shift is 1, as 'ifmmp' is clearly a shift of 1 from 'hello'
    assert result[0] == 1
    # We cannot assert the exact chi-squared value without re-running the exact calculation,
    # but we check the structure and decoded string.
    assert result[2] == 'hello'

def test_decrypt_caesar_with_chi_squared_empty_ciphertext():
    """
    Tests behavior with an empty ciphertext string.
    """
    ciphertext = ""
    # An empty string should result in an empty decoded string and a chi-squared value of 0.0
    expected = (0, 0.0, "")
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import decrypt_caesar_with_chi_squared

def test_decrypt_caesar_with_chi_squared_long_message_doctest():
    """
    Test the function using the long message provided in the doctest.
    This verifies the core functionality and the default behavior (case_sensitive=False).
    """
    ciphertext = 'dof pz aol jhlzhy jpwoly zv wvwbshy? pa pz avv lhzf av jyhjr!'
    expected = (7, 3129.228005747531, 'why is the caesar cipher so popular? it is too easy to crack!')
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_short_string_no_args():
    """
    Test the function with a short ciphertext and default arguments (no custom alphabet or frequencies).
    This verifies the second doctest example.
    """
    ciphertext = 'crybd cdbsxq'
    expected = (10, 233.35343938980898, 'short string')
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_case_sensitive_true():
    """
    Test the function when case_sensitive is True, verifying the third doctest example.
    """
    ciphertext = 'Crybd Cdbsxq'
    expected = (10, 233.35343938980898, 'Short String')
    result = decrypt_caesar_with_chi_squared(ciphertext, case_sensitive=True)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_empty_ciphertext():
    """
    Test the edge case where the input ciphertext is an empty string.
    This ensures the function handles empty input gracefully, likely returning a zero shift.
    """
    ciphertext = ""
    # When ciphertext is empty, decrypted_with_shift will be empty, chi_squared_statistic will be 0.0 for all shifts.
    # The minimum shift (0) should be chosen.
    expected = (0, 0.0, "")
    result = decrypt_caesar_with_chi_squared(ciphertext)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_invalid_input_type():
    """
    Test the case where an integer is passed instead of a string, which causes an AttributeError
    in the original code (as seen in the doctest). We expect this to fail or handle gracefully
    if possible, but based on the traceback, we test the expected failure mode or correct behavior.
    Since the original code crashes on `alphabet_letters.index(letter.lower())` if `letter` is an int,
    we test that it raises an error if the input type is wrong, as per the traceback.
    """
    with pytest.raises(AttributeError):
        decrypt_caesar_with_chi_squared(12)

def test_decrypt_caesar_with_chi_squared_custom_alphabet():
    """
    Test the functionality when a custom cipher alphabet is provided.
    This covers the path where `cipher_alphabet` is not None.
    """
    # Define a simple alphabet: A, B, C, D
    custom_alphabet = ['A', 'B', 'C', 'D']
    # Ciphertext encrypted with shift 1 (A->B, B->C, C->D, D->A)
    # Plaintext: 'ABCD' -> Ciphertext: 'BCDA'
    ciphertext = 'BCDA'
    # If shift=1 is applied to 'BCDA', it should decrypt to 'ABCD'
    expected = (1, 0.0, 'ABCD')
    result = decrypt_caesar_with_chi_squared(ciphertext, cipher_alphabet=custom_alphabet)
    assert result == expected

def test_decrypt_caesar_with_chi_squared_custom_frequencies():
    """
    Test the functionality when a custom frequencies dictionary is provided.
    This covers the path where `frequencies_dict` is provided instead of the default English frequencies.
    """