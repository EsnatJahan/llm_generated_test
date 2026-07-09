import pytest
from source_module import encrypt, decrypt, bruteforce

def test_encrypt_standard_case():
    """Tests the encrypt function with a standard input and key."""
    input_str = "Hello World"
    key = 4
    expected_output = 'HWe olordll'
    assert encrypt(input_str, key) == expected_output

def test_encrypt_key_one():
    """Tests encrypt function when key is 1."""
    input_str = "Test String"
    key = 1
    expected_output = "Test String"
    assert encrypt(input_str, key) == expected_output

def test_encrypt_string_shorter_than_key():
    """Tests encrypt function when input string length is less than or equal to key."""
    input_str = "Short"
    key = 10
    expected_output = "Short"
    assert encrypt(input_str, key) == expected_output

def test_encrypt_key_zero_raises_value_error():
    """Tests that encrypt raises ValueError when key is 0."""
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Some string", 0)

def test_encrypt_key_negative_raises_value_error():
    """Tests that encrypt raises ValueError when key is negative."""
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Some string", -5)

def test_encrypt_long_string_and_key():
    """Tests encrypt function with a longer string and a moderate key."""
    input_str = "ABCDEFGHIJ"
    key = 3
    # Manual trace for encrypt("ABCDEFGHIJ", 3):
    # lowest = 2. Cycle length = 4.
    # Pos 0: num=0. Grid[0].append('A')
    # Pos 1: num=1. Grid[1].append('B')
    # Pos 2: num=2. Grid[2].append('C')
    # Pos 3: num=1. Grid[1].append('D')
    # Pos 4: num=0. Grid[0].append('E')
    # Pos 5: num=1. Grid[1].append('F')
    # Pos 6: num=2. Grid[2].append('G')
    # Pos 7: num=1. Grid[1].append('H')
    # Pos 8: num=0. Grid[0].append('I')
    # Pos 9: num=1. Grid[1].append('J')
    # Grid 0: ['A', 'E', 'I'] -> "AEI"
    # Grid 1: ['B', 'D', 'F', 'H', 'J'] -> "BDFHJ"
    # Grid 2: ['C', 'G'] -> "CG"
    # Output: "AEIBDFHJCG"
    expected_output = "AEIBDFHJCG"
    assert encrypt(input_str, key) == expected_output

def test_encrypt_with_spaces_and_mixed_case():
    """Tests encrypt function with spaces and mixed case."""
    input_str = "Hello World"
    key = 4
    expected_output = 'HWe olordll'
    assert encrypt(input_str, key) == expected_output

def test_encrypt_empty_string():
    """Tests encrypt function with an empty input string."""
    input_str = ""
    key = 3
    expected_output = ""
    assert encrypt(input_str, key) == expected_output

def test_encrypt_with_large_key():
    """Tests encrypt function with a large key."""
    input_str = "Test"
    key = 10
    expected_output = "Test"
    assert encrypt(input_str, key) == expected_output

def test_encrypt_with_non_string_input_raises_type_error():
    """Tests that encrypt raises TypeError if input is not a string (based on doctest inference)."""
    # The doctest suggests TypeError for bytes input.
    with pytest.raises(TypeError):
        encrypt(b"This is a byte string", 5)

def test_decrypt_standard_case():
    """Tests the decrypt function with a known encrypted string and key."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import encrypt, decrypt, bruteforce

def test_encrypt_key_one():
    """Test encrypt function when key is 1, which should return the input string."""
    # FIX: Ensure the branch where key == 1 returns input_string is covered.
    assert encrypt("Test", 1) == "Test"

def test_encrypt_string_shorter_than_key():
    """Test encrypt function when input string length is less than or equal to the key."""
    # FIX: Ensure the branch where len(input_string) <= key returns input_string is covered.
    assert encrypt("Short", 5) == "Short"

def test_encrypt_key_zero_raises_value_error():
    """Test encrypt function raises ValueError when key is 0."""
    # This test is likely already passing, but kept for completeness based on coverage goals.
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Test", 0)

def test_encrypt_key_negative_raises_value_error():
    """Test encrypt function raises ValueError when key is negative."""
    # This test is likely already passing, but kept for completeness based on coverage goals.
    with pytest.raises(ValueError, match="Height of grid can't be 0 or negative"):
        encrypt("Test", -1)

def test_encrypt_standard_case():
    """Test encrypt function with the documented standard case."""
    # This test is likely already passing, but kept for completeness.
    assert encrypt("Hello World", 4) == 'HWe olordll'

def test_encrypt_with_spaces_and_mixed_case():
    """Test encrypt function with mixed case and spaces."""
    # This test is likely already passing, but kept for completeness.
    assert encrypt("This is a message", 3) == 'Tsae ssae gme'

def test_encrypt_empty_string():
    """Test encrypt function with an empty input string."""
    # FIX: Test the behavior for an empty string input.
    assert encrypt("", 3) == ""

def test_encrypt_with_byte_string_raises_type_error():
    """Test encrypt function raises TypeError when input is bytes instead of str."""
    # FIX: Test the behavior documented in doctest for byte strings.
    with pytest.raises(TypeError, match="expected str instance, int found"):
        encrypt(b"This is a byte string", 5)

def test_encrypt_key_large_enough_for_no_change():
    """Test encrypt function where key is large enough that the output equals input."""
    # FIX: Test a case where key is large, ensuring the logic handles it correctly (should return input_string if len <= key, but here we test a case where it might not be trivial).
    # Based on logic: if len(input_string) <= key, it returns input_string.
    assert encrypt("Short", 10) == "Short"

def test_encrypt_boundary_case_just_above_key_limit():
    """Test encrypt function where input length is exactly key."""
    # FIX: Test the boundary condition where len(input_string) == key.
    assert encrypt("ABCDE", 5) == "ABCDE"

def test_encrypt_key_two_zigzag_pattern():
    """Test encrypt function with a key of 2 to check zigzag logic."""
    # FIX: Test a key that forces a clear zigzag pattern (key=2, lowest=1, lowest*2=2).
    # Input: "ABCDE", Key=2. Grid height 2.
    # Pos 0: num = 0 % 2 = 0. min(0, 2-0) = 0. Grid[0].append('A')
    # Pos 1: num = 1 % 2 = 1. min(1, 2-1) = 1. Grid[1].append('B')
    # Pos 2: num = 2 % 2 = 0. min(0, 2-0) = 0. Grid[0].append('C')
    # Pos 3: num = 3 % 2 = 1. min(1, 2-1) = 1. Grid[1].append('D')
    # Pos 4: num = 4 % 2 = 0. min(0, 2-0) = 0. Grid[0].