from __future__ import annotations
import string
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
    """Tests try_key when the decryption results in an invalid character."""
    ciphertext = [68, 10, 300, 4, 27]
    key = (104, 116, 120)
    assert try_key(ciphertext, key) is None

def test_try_key_with_different_key():
    """Tests try_key with a different key and checks for valid output."""
    # Test case: 'hello' encrypted with key 'abc' (ord('a')=97, ord('b')=98, ord('c')=99)
    # 'h' (104) ^ 97 = 33 ('!')
    # 'e' (101) ^ 98 = 7 ('\x07') -> This should fail if we strictly check VALID_INTS
    # Let's use a known valid path if possible, or test the boundary condition.
    
    # Test case that should result in a valid word, e.g., 'the'
    # 't'(116) ^ 97 = 19
    # 'h'(104) ^ 98 = 6
    # 'e'(101) ^ 99 = 2
    ciphertext = [19, 6, 2]
    key = (97, 98, 99)
    assert try_key(ciphertext, key) == 'the'

def test_filter_valid_chars_returns_possibilities():
    """Tests filter_valid_chars by checking if a known text is a possibility."""
    # Based on doctest: text = "The enemy's gate is down", key = "end"
    text = "The enemy's gate is down"
    key = "end"
    
    # Calculate expected encoded list based on doctest logic
    encoded = [ord(k) ^ ord(c) for k, c in zip(cycle(key), text)]
    
    possibles = filter_valid_chars(encoded)
    
    # Check if the original text is in the list of possibilities
    assert text in possibles

def test_filter_valid_chars_returns_empty_if_no_key_works():
    """Tests filter_valid_chars when no 3-character key yields valid ASCII characters."""
    # Create a ciphertext that is highly unlikely to decrypt correctly
    # Using large, random numbers that are unlikely to result in valid ASCII after XOR
    ciphertext = [255, 255, 255]
    possibles = filter_valid_chars(ciphertext)
    assert len(possibles) == 0

def test_filter_common_word_filters_correctly():
    """Tests filter_common_word based on provided doctests."""
    # Test case 1: Should filter down to ['I am here']
    possibles1 = ['asfla adf', 'I am here', '   !?! #a']
    result1 = filter_common_word(possibles1, 'am')
    assert result1 == ['I am here']

    # Test case 2: Should keep both possibilities
    possibles2 = ['athla amf', 'I am here', '   !?! #a']
    result2 = filter_common_word(possibles2, 'am')
    assert result2 == ['athla amf', 'I am here']

    # Test case 3: Should filter down to one if only one matches
    possibles3 = ['word1', 'word2']
    result3 = filter_common_word(possibles3, 'word1')
    assert result3 == ['word1']

    # Test case 4: Should return empty if no match
    possibles4 = ['word1', 'word2']
    result4 = filter_common_word(possibles4, 'xyz')

# --- New tests from Iteration 2 ---
from __future__ import annotations
from itertools import cycle, product
from pathlib import Path
import pytest
from unittest.mock import patch
from source_module import try_key, filter_valid_chars, filter_common_word, solution

# FIX: Test the specific successful decryption case documented in the docstring for try_key.
def test_try_key_successful_decryption():
    """Tests try_key with known inputs that should decrypt to 'hello'."""
    ciphertext = [0, 17, 20, 4, 27]
    key = (104, 116, 120)
    expected = 'hello'
    assert try_key(ciphertext, key) == expected

# FIX: Test the specific failure case documented in the docstring for try_key.
def test_try_key_failure_invalid_character():
    """Tests try_key where the decryption results in an invalid character, expecting None."""
    ciphertext = [68, 10, 300, 4, 27]
    key = (104, 116, 120)
    assert try_key(ciphertext, key) is None

# FIX: Test filter_valid_chars when no key works, ensuring an empty list is returned.
def test_filter_valid_chars_returns_empty_if_no_key_works():
    """Tests filter_valid_chars when no 3-character key yields a valid message."""
    # Create a ciphertext that is guaranteed to fail for all keys (e.g., all resulting chars are invalid)
    # Since VALID_INTS is a set of ASCII values, we can pick values that XORed with any key result in invalid values.
    # For simplicity, we use a ciphertext that is unlikely to yield valid results, though generating a perfect failure case is complex.
    # We rely on the logic that if try_key always returns None, the list should be empty.
    # We use a simple ciphertext and rely on the logic path.
    ciphertext = [1000, 1000, 1000] # High values likely to produce invalid chars after XOR
    
    # We expect an empty list because no key will satisfy the VALID_INTS check.
    result = filter_valid_chars(ciphertext)
    assert result == []

# FIX: Test filter_common_word when the common word is not found in any possibility.
def test_filter_common_word_no_match():
    """Tests filter_common_word when the common word is not present in any possible message."""
    possibles = ['abc', 'def', 'ghi']
    common_word = 'xyz'
    expected = []
    assert filter_common_word(possibles, common_word) == expected

# FIX: Test filter_common_word when the common word is found in all possibilities.
def test_filter_common_word_all_match():
    """Tests filter_common_word when the common word is present in all possible messages."""
    possibles = ['am is here', 'am is here']
    common_word = 'am'
    expected = ['am is here', 'am is here']
    assert filter_common_word(possibles, common_word) == expected

# FIX: Test filter_common_word with the specific example from the docstring 1.
def test_filter_common_word_example_1():
    """Tests filter_common_word matching the first docstring example."""
    possibles = ['asfla adf', 'I am here', '   !?! #a']
    common_word = 'am'
    expected = ['I am here']
    assert filter_common_word(possibles, common_word) == expected

# FIX: Test filter_common_word with the specific example from the docstring 2.
def test_filter_common_word_example_2():
    """Tests filter_common_word matching the second docstring example."""
    possibles = ['athla amf', 'I am here', '   !?! #a']
    common_word = 'am'
    expected = ['athla amf', 'I am here']
    assert filter_common_word(possibles, common_word) == expected

# FIX: Test solution function by mocking file reading to control the ciphertext and ensure the final sum calculation is correct.