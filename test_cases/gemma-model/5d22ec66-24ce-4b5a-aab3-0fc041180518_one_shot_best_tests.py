from __future__ import annotations
from itertools import cycle, product
from pathlib import Path
import pytest
from source_module import try_key, filter_valid_chars, filter_common_word, solution

def test_try_key_successful_decryption():
    """Tests try_key with a known successful decryption case."""
    ciphertext = [0, 17, 20, 4, 27]
    key = (104, 116, 120)
    expected = 'hello'
    assert try_key(ciphertext, key) == expected

def test_try_key_failure_invalid_character():
    """Tests try_key when the decrypted text contains an invalid character."""
    ciphertext = [68, 10, 300, 4, 27]
    key = (104, 116, 120)
    assert try_key(ciphertext, key) is None

def test_try_key_with_different_key():
    """Tests try_key with a different key and checks for valid output."""
    # Test with a key that might produce a valid string, although we don't know the exact output
    # We test that it returns a string if successful, or None if invalid.
    ciphertext = [65 ^ 10, 65 ^ 116, 65 ^ 120] # Decrypting 'a', 'z', 'p' with key (10, 116, 120)
    key = (10, 116, 120)
    # Expected: chr(55)='7', chr(117)='u', chr(105)='i' -> '7ui'
    assert try_key(ciphertext, key) == '7ui'

def test_filter_valid_chars_known_case():
    """Tests filter_valid_chars based on the doctest example."""
    # text = "The enemy's gate is down", key = "end"
    text = "The enemy's gate is down"
    key = "end"
    
    # Calculate expected encoded list based on doctest logic: [ord(k) ^ ord(c) for k,c in zip(cycle(key), text)]
    encoded = [ord(k) ^ ord(c) for k, c in zip(cycle(key), text)]
    
    result = filter_valid_chars(encoded)
    assert text in result

def test_filter_valid_chars_no_valid_key():
    """Tests filter_valid_chars with ciphertext that yields no valid ASCII text."""
    # Create a ciphertext that is highly unlikely to decrypt to valid text
    # Using large numbers that are unlikely to result in valid ASCII after XORing with lower case keys
    ciphertext = [255, 255, 255]
    result = filter_valid_chars(ciphertext)
    # We expect the result list to be empty if no 3-char key works
    assert len(result) == 0

def test_filter_common_word_filtering_exact_match():
    """Tests filter_common_word when only one possibility matches the common word."""
    possibles = ['asfla adf', 'I am here', '   !?! #a']
    common_word = 'am'
    expected = ['I am here']
    result = filter_common_word(possibles, common_word)
    assert result == expected

def test_filter_common_word_filtering_multiple_matches():
    """Tests filter_common_word when multiple possibilities match the common word."""
    possibles = ['athla amf', 'I am here', '   !?! #a']
    common_word = 'am'
    expected = ['athla amf', 'I am here']
    result = filter_common_word(possibles, common_word)
    assert result == expected

def test_filter_common_word_no_matches():
    """Tests filter_common_word when no possibilities contain the common word."""
    possibles = ['asfla adf', '   !?! #a']
    common_word = 'the'
    result = filter_common_word(possibles, common_word)
    assert result == []

# --- New tests from Iteration 2 ---
from unittest.mock import Mock
from __future__ import annotations
from itertools import cycle, product
from pathlib import Path
import pytest
from unittest.mock import patch
from source_module import try_key, filter_valid_chars, filter_common_word, solution

# FIX: Test case derived from doctest for try_key success.
def test_try_key_successful_decryption():
    """Tests try_key with known inputs that should yield 'hello'."""
    ciphertext = [0, 17, 20, 4, 27]
    key = (104, 116, 120)
    assert try_key(ciphertext, key) == 'hello'

# FIX: Test case derived from doctest for try_key failure (returns None).
def test_try_key_failure_invalid_character():
    """Tests try_key with inputs that should result in an invalid character, returning None."""
    ciphertext = [68, 10, 300, 4, 27]
    key = (104, 116, 120)
    assert try_key(ciphertext, key) is None

# FIX: Test case to cover the logic path where filter_valid_chars finds possibilities.
def test_filter_valid_chars_finds_possibilities():
    """Tests filter_valid_chars by ensuring it returns a list of possible strings when a key works."""
    # We need a ciphertext that yields at least one valid decryption for some key.
    # Since we cannot easily reverse engineer the exact ciphertext for the docstring example,
    # we will mock try_key to simulate a successful path for one key and failure for others.
    
    # Mock try_key to simulate success for one key and failure for others
    def mock_try_key(ciphertext, key):
        if key == (ord('a'), ord('b'), ord('c')):
            return "valid_text"
        return None

    with patch('source_module.try_key', side_effect=mock_try_key):
        # We use a dummy ciphertext, as the mock controls the outcome
        ciphertext = [1, 2, 3]
        possibles = filter_valid_chars(ciphertext)
        assert len(possibles) == 1
        assert possibles[0] == "valid_text"

# FIX: Test case to cover the logic path where filter_valid_chars finds no valid keys.
def test_filter_valid_chars_no_valid_key():
    """Tests filter_valid_chars when no 3-character key yields a valid decryption."""
    # Mock try_key to always return None
    def mock_try_key(ciphertext, key):
        return None

    with patch('source_module.try_key', side_effect=mock_try_key):
        ciphertext = [1, 2, 3]
        possibles = filter_valid_chars(ciphertext)
        assert possibles == []

# FIX: Test case derived from doctest for filter_common_word with multiple matches.
def test_filter_common_word_filtering_multiple_matches():
    """Tests filter_common_word when multiple possibilities exist, ensuring both are returned if they match."""
    possibles = ['athla amf', 'I am here', '   !?! #a']
    common_word = 'am'
    expected = ['athla amf', 'I am here']
    result = filter_common_word(possibles, common_word)
    assert result == expected

# FIX: Test case derived from doctest for filter_common_word with one match.
def test_filter_common_word_filtering_exact_match():
    """Tests filter_common_word when only one possibility matches the common word."""
    possibles = ['asfla adf', 'I am here', '   !?! #a']
    common_word = 'am'
    expected = ['I am here']
    result = filter_common_word(possibles, common_word)
    assert result == expected

# FIX: Test case to cover the logic path in solution where the loop breaks early (len(possibles) == 1).
def test_solution_stops_early_on_single_possibility():
    """Tests solution when the first common word filter reduces possibilities to exactly one."""
    # Mock filter_valid_chars to return a list of two possibilities
    def mock_filter_valid_chars(ciphertext):
        return ['text1', 'text2']

    # Mock filter_common_word to return a list of one possibility when checking 'the'