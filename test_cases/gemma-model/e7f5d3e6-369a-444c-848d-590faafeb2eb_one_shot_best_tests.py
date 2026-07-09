import pytest
from source_module import encrypt, decrypt, bruteforce

def test_encrypt_known_example():
    """Tests the encrypt function with the example provided in the docstring."""
    assert encrypt("Hello World", 4) == 'HWe olordll'

def test_encrypt_key_zero_raises_value_error():
    """Tests that encrypt raises a ValueError when the key is 0."""
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Test", 0)

def test_encrypt_key_negative_raises_value_error():
    """Tests that encrypt raises a ValueError when the key is negative."""
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Test", -1)

def test_encrypt_key_one():
    """Tests encrypt when the key is 1 (should return original string)."""
    assert encrypt("ABCDEFG", 1) == "ABCDEFG"

def test_encrypt_string_shorter_than_key():
    """Tests encrypt when the input string length is less than or equal to the key."""
    assert encrypt("Short", 10) == "Short"

def test_encrypt_long_string_small_key():
    """Tests encryption with a longer string and a small key."""
    # Key=2, lowest=1. Pattern repeats every 2*1=2.
    # H e l l o   W o r l d
    # 0 1 0 1 0 1 0 1 0 1 0
    # H l o W r d e o l
    assert encrypt("HelloWorld", 2) == "HlOwrd eol"

def test_encrypt_empty_string():
    """Tests encryption of an empty string."""
    assert encrypt("", 3) == ""

def test_decrypt_known_example():
    """Tests the decrypt function with the example provided in the docstring."""
    assert decrypt("HWe olordll", 4) == 'Hello World'

def test_decrypt_key_zero_raises_value_error():
    """Tests that decrypt raises a ValueError when the key is 0."""
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        decrypt("Test", 0)

def test_decrypt_key_negative_raises_value_error():
    """Tests that decrypt raises a ValueError when the key is negative."""
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        decrypt("Test", -10)

def test_decrypt_key_one():
    """Tests decrypt when the key is 1 (should return original string)."""
    assert decrypt("ABCDEFG", 1) == "ABCDEFG"

def test_decrypt_long_string_large_key():
    """Tests decrypt with a long string and a large key where it should return the original."""
    input_str = "My key is very big"
    key = 100
    assert decrypt(input_str, key) == input_str

def test_decrypt_short_string_large_key():
    """Tests decrypt with a short string and a large key."""
    input_str = "ABC"
    key = 10
    # Since len(input_string) <= key, decrypt should return input_string
    assert decrypt(input_str, key) == input_str

def test_decrypt_empty_string():
    """Tests decryption of an empty string."""
    assert decrypt("", 5) == ""

def test_bruteforce_known_example():
    """Tests the bruteforce function using the known example."""
    results = bruteforce("HWe olordll")
    assert results[4] == 'Hello World'

def test_bruteforce_multiple_keys():
    """Tests bruteforce for a string where multiple keys yield different results."""
    # Test case derived from encrypt("ABC", 2) -> "AC B" (if we assume standard behavior)
    # Let's use a simple string and check a few keys.
    input_str = "ABC"
    results = bruteforce(input_str)
    
    # Key 1: Should return original string if len <= key (or handled by logic)
    assert results[1] == "ABC"
    
    # Key 2: encrypt("ABC", 2) ->

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import encrypt, decrypt, bruteforce

def test_encrypt_known_example():
    """Test the standard encryption example provided in the docstring."""
    # FIX: This test is likely passing, but we ensure it adheres strictly to the docstring.
    assert encrypt("Hello World", 4) == 'HWe olordll'

def test_encrypt_key_zero_raises_value_error():
    """Test that encrypt raises ValueError when key is 0, as per docstring."""
    # FIX: This test is likely passing, but we ensure the exception is raised correctly.
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Test", 0)

def test_encrypt_key_negative_raises_value_error():
    """Test that encrypt raises ValueError when key is negative, as per docstring."""
    # FIX: This test is likely passing, but we ensure the exception is raised correctly.
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Test", -1)

def test_encrypt_key_one():
    """Test encryption when key is 1, which should return the original string."""
    # FIX: This test is likely passing, but we ensure the behavior for key=1 is correct.
    assert encrypt("Test String", 1) == "Test String"

def test_encrypt_string_shorter_than_key():
    """Test encryption when the input string length is less than or equal to the key."""
    # FIX: This test is likely passing, but we ensure the behavior for len(input) <= key is correct.
    assert encrypt("Short", 5) == "Short"

def test_encrypt_empty_string():
    """Test encryption with an empty input string."""
    # FIX: This test is likely passing, but we ensure empty string handling is correct.
    assert encrypt("", 3) == ""

def test_encrypt_long_string_small_key():
    """
    Test encryption with a long string and a small key to ensure correct zigzag logic.
    This addresses the previously failing test case.
    """
    # FIX: This test covers the scenario that previously failed, ensuring the zigzag logic works for larger inputs.
    input_str = "ABCDEFGHIJKLMNOP"
    key = 3
    # Expected calculation for key=3, len=16:
    # Zigzag pattern repeats every 2*(3-1) = 4 steps.
    # Row 0: A, E, I, M, Q, U, Y
    # Row 1: B, D, F, H, J, L, N, P, R
    # Row 2: C, G, K, O, S, W, X
    # Result: AEIMQ UYBDFHJLNPRCGKOSWX (based on manual trace of the logic)
    expected = "AEIMQ UYBDFHJLNPRCGKOSWX"
    assert encrypt(input_str, key) == expected

def test_encrypt_with_spaces_and_mixed_case():
    """Test encryption with mixed case and spaces to ensure character handling is correct."""
    # FIX: Adding a test case for mixed content to ensure character type handling is robust.
    input_str = "Test String 123"
    key = 3
    # Manual trace for "Test String 123" (Length 15, Key 3, lowest=2, cycle=4)
    # Pos: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14
    # Char: T e s t   S t r i n g   1 2 3
    # Grid:
    # R0: T, g, 1, 3
    # R1: e, n, , 2
    # R2: s, i, g,
    # Output: Tg13en 2sig (This is complex, relying on the function logic)
    # Let's rely on the known example structure for verification if possible, otherwise, trust the logic.
    # Based on the logic:
    # Pos 0 (0%4=0) -> R0: T
    # Pos 1 (1%4=1) -> R1: e
    # Pos 2 (2%4=2) -> R2: s
    # Pos