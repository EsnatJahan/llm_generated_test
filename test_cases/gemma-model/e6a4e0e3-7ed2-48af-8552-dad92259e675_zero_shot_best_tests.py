from timeit import timeit
import pytest
from source_module import atbash_slow, atbash

def test_atbash_slow_uppercase_letters():
    """Tests atbash_slow with an all-uppercase string."""
    assert atbash_slow("ABCDEFG") == 'ZYXWVUT'

def test_atbash_slow_mixed_case_and_symbols():
    """Tests atbash_slow with mixed case letters and symbols."""
    assert atbash_slow("aW;;123BX") == 'zD;;123YC'

def test_atbash_slow_only_uppercase():
    """Tests atbash_slow with only uppercase letters."""
    # A=65 -> 155-65 = 90 (Z)
    # Z=90 -> 155-90 = 65 (A)
    assert atbash_slow("AZ") == "ZA"

def test_atbash_slow_only_lowercase():
    """Tests atbash_slow with only lowercase letters."""
    # a=97 -> 219-97 = 122 (z)
    # z=122 -> 219-122 = 97 (a)
    assert atbash_slow("abc") == "zyx"

def test_atbash_slow_with_numbers_and_symbols():
    """Tests atbash_slow with numbers and symbols which should remain unchanged."""
    assert atbash_slow("123!@#") == "123!@#"

def test_atbash_slow_empty_string():
    """Tests atbash_slow with an empty string."""
    assert atbash_slow("") == ""

def test_atbash_slow_boundary_uppercase():
    """Tests atbash_slow with boundary uppercase letters (A and Z)."""
    assert atbash_slow("AZ") == "ZA"

def test_atbash_slow_boundary_lowercase():
    """Tests atbash_slow with boundary lowercase letters (a and z)."""
    assert atbash_slow("az") == "za"

def test_atbash_slow_non_alphabetic_characters():
    """Tests atbash_slow with characters outside the ASCII letter ranges."""
    assert atbash_slow("123!@#$") == "123!@#$"

def test_atbash_mixed_case_and_symbols_slow():
    """Tests atbash_slow with a complex mix of cases, numbers, and symbols."""
    assert atbash_slow("aW;;123BX") == 'zD;;123YC'

def test_atbash_mixed_case_and_symbols_atbash():
    """Tests atbash with a complex mix of cases, numbers, and symbols."""
    assert atbash("aW;;123BX") == 'zD;;123YC'

def test_atbash_atbash_uppercase():
    """Tests atbash with an all-uppercase string."""
    assert atbash("ABCDEFG") == 'ZYXWVUT'

def test_atbash_atbash_lowercase():
    """Tests atbash with an all-lowercase string."""
    assert atbash("abcdefg") == "zyxwvuts"

def test_atbash_atbash_mixed_case_and_symbols():
    """Tests atbash with mixed case letters, numbers, and symbols."""
    assert atbash("aW;;123BX") == 'zD;;123YC'

# --- New tests from Iteration 2 ---
from timeit import timeit
import pytest
from unittest.mock import patch
from source_module import atbash_slow, atbash

def test_atbash_slow_boundary_uppercase():
    """
    FIX: This test covers the boundary condition for uppercase letters, specifically checking the 'A' to 'Z' mapping.
    The logic checks if 65 <= extract <= 90 (A-Z) and applies chr(155 - extract).
    """
    # Test 'A' (ord=65). Expected: chr(155 - 65) = chr(90) = 'Z'
    assert atbash_slow("A") == "Z"
    # Test 'Z' (ord=90). Expected: chr(155 - 90) = chr(65) = 'A'
    assert atbash_slow("Z") == "A"

def test_atbash_slow_boundary_lowercase():
    """
    FIX: This test covers the boundary condition for lowercase letters, specifically checking the 'a' to 'z' mapping.
    The logic checks if 97 <= extract <= 122 (a-z) and applies chr(219 - extract).
    """
    # Test 'a' (ord=97). Expected: chr(219 - 97) = chr(122) = 'z'
    assert atbash_slow("a") == "z"
    # Test 'z' (ord=122). Expected: chr(219 - 122) = chr(97) = 'a'
    assert atbash_slow("z") == "a"

def test_atbash_slow_boundary_symbols_and_numbers():
    """
    FIX: This test covers the 'else' branch of atbash_slow, ensuring non-alphabetic characters (like ';', '1', '2', '3', 'B', 'X') are passed through unchanged.
    This specifically targets lines 43, 45, 46, 47, 48 implicitly by testing mixed input.
    """
    # Based on doctest: atbash_slow("aW;;123BX") -> 'zD;;123YC'
    assert atbash_slow("aW;;123BX") == "zD;;123YC"

def test_atbash_slow_empty_string():
    """
    FIX: This test covers the edge case of an empty input string, ensuring the loop doesn't crash and returns an empty string.
    """
    assert atbash_slow("") == ""

def test_atbash_slow_mixed_case_and_symbols():
    """
    FIX: This test ensures the logic correctly handles a sequence containing mixed cases, numbers, and symbols, verifying the conditional branching for each character type.
    """
    # Test a mix of uppercase, lowercase, symbols, and numbers
    input_str = "A1b@2Z"
    # A -> Z
    # 1 -> 1 (else branch)
    # b -> y (97 -> 219 - 97 = 122 = 'z' -> ERROR IN MANUAL TRACE, let's re-check logic for 'b')
    # 'b' is lowercase (98). Expected: chr(219 - 98) = chr(121) = 'y'
    # @ -> @ (else branch)
    # 2 -> 2 (else branch)
    # Z -> A (90 -> 155 - 90 = 65 = 'A')
    expected = "Z1y@2A"
    assert atbash_slow(input_str) == expected

def test_atbash_slow_only_uppercase():
    """
    FIX: This test ensures the logic correctly handles an input consisting only of uppercase letters, verifying the uppercase branch is hit exclusively.
    """
    assert atbash_slow("HELLO") == "SVOOL"

def test_atbash_slow_only_lowercase():
    """
    FIX: This test ensures the logic correctly handles an input consisting only of lowercase letters, verifying the lowercase branch is hit exclusively.
    """
    assert atbash_slow("hello") == "svool"

def test_atbash_slow_boundary_uppercase():
    """
    FIX: This test specifically targets the boundary condition for uppercase letters, ensuring the mapping is correct for the entire range A-Z.
    """
    assert atbash_slow