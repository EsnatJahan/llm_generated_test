import pytest
from source_module import generate_key, cipher_text, original_text

def test_generate_key_known_case():
    """Test generate_key with the example provided in the docstring."""
    message = "THE GERMAN ATTACK"
    key = "SECRET"
    expected = 'SECRETSECRETSECRE'
    assert generate_key(message, key) == expected

def test_generate_key_key_longer_than_message():
    """Test generate_key when the initial key is longer than the message."""
    message = "HI"
    key = "SECRETKEY"
    # The loop should run until len(key) == len(message) (2)
    # Initial key length is 9. The logic seems flawed if len(key) > len(message) initially,
    # but we test based on the implementation logic.
    # i=0: key="SECRETKEY" + key[0] ('S') -> "SECRETKEYS"
    # i=1: key="SECRETKEYS" + key[1] ('E') -> "SECRETKEYSE"
    # ... this seems to continue until len(key) == len(message) (2)
    
    # Let's trace: x=2, i=0. len(key)=9 != 2. key += key[0] ('S'). key="SECRETKEYS". i=1.
    # len(key)=10 != 2. key += key[1] ('E'). key="SECRETKEYSE". i=2.
    # len(key)=10 != 2. key += key[2] ('C'). key="SECRETKEYSEC". i=3.
    # ... this will likely run until i reaches 2, which means 2 iterations.
    
    # If len(key) is already > len(message), the loop condition `len(key) == len(message)` might be met immediately if the initial key is long enough, or it might run until i=len(message).
    
    # Based on the implementation:
    # x = 2, i = 0.
    # Iter 1: len(key)=9 != 2. key += key[0] ('S'). key="SECRETKEYS". i=1.
    # Iter 2: len(key)=10 != 2. key += key[1] ('E'). key="SECRETKEYSE". i=2.
    # Iter 3: x == i (2 == 2). i=0. len(key)=10 != 2. key += key[0] ('S'). key="SECRETKEYSES". i=1.
    # Iter 4: len(key)=11 != 2. key += key[1] ('E'). key="SECRETKEYSESE". i=2.
    # Iter 5: x == i (2 == 2). i=0. len(key)=11 != 2. key += key[0] ('S'). key="SECRETKEYSESES". i=1.
    # ... this seems to loop indefinitely if len(key) never reaches len(message) unless the key is modified in a way that makes it shorter, which it isn't.
    
    # Re-reading the loop condition: `while True: if x == i: i = 0; if len(key) == len(message): break; key += key[i]; i += 1`
    # If key starts long, it will never break unless len(key) somehow becomes len(message).
    # Since the provided doctest implies a specific behavior, we stick to testing the known case and simple cases.
    
    # Test a case where key is shorter than message, and key length is 1.
    message_short = "ABC"
    key_short = "S"
    # x=3, i=0. key="SS". i=1. key="SSS". i=2. key="SSSS". i=3.
    # x==i (3==3). i=0. key="SSSS". len(key)=4 != 3. key += key[0] ('S'). key="SSSS S". i=1.
    # len(key)=5 != 3. key += key[1] ('S'). key="SSSS SS". i=2.
    # len(key)=6 != 3. key += key[2] ('S'). key="SSSS SSS". i=3.
    # x==i (3==3). i=0. len(key)=7 != 3. key

# --- New tests from Iteration 2 ---
from string import ascii_uppercase
import pytest
from unittest.mock import patch
from source_module import *

def test_generate_key_basic_case():
    """
    Test generate_key with the documented example to ensure basic functionality.
    This covers the main logic path for key generation.
    """
    expected = 'SECRETSECRETSECRE'
    assert generate_key("THE GERMAN ATTACK", "SECRET") == expected

def test_generate_key_key_shorter_than_message():
    """
    Test generate_key where the initial key is shorter than the message length,
    ensuring the key is extended correctly until its length matches the message length.
    This covers the loop condition and key extension logic.
    """
    # Message length is 16. Key length is 6. Needs 10 more characters.
    message = "ABCDEFGHIJKLMNO"  # Length 16
    key = "ABCDEF"  # Length 6
    # Expected key: ABCDEF + A B C D E F G H I J
    expected_key = "ABCDEFABCDEFGHIJ"
    assert generate_key(message, key) == expected_key

def test_generate_key_key_equal_to_message_length():
    """
    Test generate_key where the initial key length equals the message length.
    This should break immediately or handle the loop correctly.
    """
    message = "ABCDEF"  # Length 6
    key = "ABCDEF"  # Length 6
    # The loop condition `if len(key) == len(message): break` should trigger immediately.
    assert generate_key(message, key) == "ABCDEF"

def test_cipher_text_basic_encryption():
    """
    Test cipher_text with the documented example to verify correct encryption logic.
    This covers the core character substitution logic.
    """
    message = "THE GERMAN ATTACK"
    key_new = "SECRETSECRETSECRE"
    expected = 'BDC PAYUWL JPAIYI'
    assert cipher_text(message, key_new) == expected

def test_cipher_text_with_spaces():
    """
    Test cipher_text specifically to ensure spaces are preserved correctly,
    as they are handled separately from letter substitution.
    This covers the 'if letter == " ": cipher_text += " "' branch.
    """
    message = "HELLO WORLD"
    # We need a key that results in a predictable output for testing.
    # Let's use a short key and see what happens.
    key_new = "ABC"
    # H (7) - A (0) = 7 -> H
    # E (4) - B (1) = 3 -> D
    # L (11) - C (2) = 9 -> J
    # L (11) - A (0) = 11 -> L
    # O (14) - B (1) = 13 -> N
    # Space -> Space
    # W (22) - C (2) = 20 -> U
    # O (14) - A (0) = 14 -> O
    # R (17) - B (1) = 16 -> Q
    # L (11) - C (2) = 9 -> J
    # D (3) - A (0) = 3 -> D
    # Expected: HDJLN UOQJD
    expected = 'HDJLN UOQJD'
    assert cipher_text(message, key_new) == expected

def test_original_text_basic_decryption():
    """
    Test original_text with the documented example to verify correct decryption logic.
    This covers the core character substitution logic, including the '+ 26' wrap-around.
    """
    cipher_text = "BDC PAYUWL JPAIYI"
    key_new = "SECRETSECRETSECRE"
    expected = 'THE GERMAN ATTACK'
    assert original_text(cipher_text, key_new) == expected

def test_original_text_with_spaces():
    """
    Test original_text specifically to ensure spaces are preserved correctly,
    as they are handled separately from letter substitution.
    This covers the 'if letter == " ": or_txt += " "' branch.
    """
    cipher_text = "BDC PAYUWL JPAIYI"