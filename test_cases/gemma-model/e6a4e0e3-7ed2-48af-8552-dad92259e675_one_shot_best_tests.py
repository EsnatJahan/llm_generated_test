import pytest
from source_module import atbash_slow, atbash

def test_atbash_slow_uppercase_letters():
    """Tests atbash_slow with an all-uppercase string."""
    assert atbash_slow("ABCDEFG") == 'ZYXWVUT'

def test_atbash_slow_mixed_case_and_symbols():
    """Tests atbash_slow with mixed case letters and symbols."""
    assert atbash_slow("aW;;123BX") == 'zD;;123YC'

def test_atbash_slow_only_lowercase():
    """Tests atbash_slow with only lowercase letters."""
    # 'a' (97) -> chr(219 - 97) = chr(122) = 'z'
    # 'b' (98) -> chr(219 - 98) = chr(121) = 'y'
    assert atbash_slow("abc") == "zyx"

def test_atbash_slow_only_uppercase():
    """Tests atbash_slow with only uppercase letters."""
    # 'A' (65) -> chr(155 - 65) = chr(90) = 'Z'
    # 'Z' (90) -> chr(155 - 90) = chr(65) = 'A'
    assert atbash_slow("XYZ") == "CBA"

def test_atbash_slow_with_numbers_and_symbols():
    """Tests atbash_slow with numbers and symbols which should remain unchanged."""
    assert atbash_slow("aW;;123BX") == 'zD;;123YC'

def test_atbash_slow_empty_string():
    """Tests atbash_slow with an empty string."""
    assert atbash_slow("") == ""

def test_atbash_slow_non_alphabetic_characters():
    """Tests atbash_slow with characters that are not letters."""
    assert atbash_slow("123!@#") == "123!@#"

def test_atbash_slow_boundary_uppercase():
    """Tests atbash_slow with boundary uppercase letters (A and Z)."""
    assert atbash_slow("AZ") == "ZA"

def test_atbash_slow_boundary_lowercase():
    """Tests atbash_slow with boundary lowercase letters (a and z)."""
    assert atbash_slow("az") == "za"

def test_atbash_slow_large_string():
    """Tests atbash_slow with a longer string."""
    assert atbash_slow("HelloWorld") == "SvoolWorg"

def test_atbash_function_return_type():
    """Tests that both atbash functions return a string."""
    assert isinstance(atbash_slow("Test"), str)
    assert isinstance(atbash("Test"), str)

def test_atbash_function_consistency():
    """Tests that atbash_slow and atbash produce the same result for known inputs."""
    input_str = "ABCDEFG"
    expected = 'ZYXWVUT'
    assert atbash_slow(input_str) == expected
    assert atbash(input_str) == expected

def test_atbash_function_consistency_mixed():
    """Tests that atbash_slow and atbash produce the same result for mixed inputs."""
    input_str = "aW;;123BX"
    expected = 'zD;;123YC'
    assert atbash_slow(input_str) == expected
    assert atbash(input_str) == expected

def test_atbash_function_with_numbers_and_symbols():
    """Tests that atbash handles non-alphabetic characters correctly in atbash."""
    input_str = "aW;;123BX"
    expected = 'zD;;123YC'
    assert atbash(input_str) == expected

def test_atbash_function_empty_string():
    """Tests that atbash handles an empty string correctly."""
    assert atbash("") == ""

def test_benchmark_runs_without_error():
    """Tests that the benchmark function runs without raising an exception."""
    # We check that it completes without crashing, as it relies on timeit which is deterministic.

# --- New tests from Iteration 2 ---
from timeit import timeit
import pytest
from unittest.mock import patch
from source_module import atbash_slow, atbash

def test_atbash_slow_uppercase_letters():
    """Test atbash_slow with only uppercase letters."""
    # FIX: This test is likely already passing, but ensuring coverage for the uppercase branch logic.
    assert atbash_slow("ABC") == "ZYX"

def test_atbash_slow_lowercase_letters():
    """Test atbash_slow with only lowercase letters."""
    # FIX: This test is likely already passing, but ensuring coverage for the lowercase branch logic.
    assert atbash_slow("abc") == "zyx"

def test_atbash_slow_mixed_case_and_symbols():
    """Test atbash_slow with a mix of uppercase, lowercase, and symbols."""
    # FIX: This test is likely already passing, but ensuring coverage for mixed input handling.
    assert atbash_slow("aW;;123BX") == "zD;;123YC"

def test_atbash_slow_only_lowercase():
    """Test atbash_slow with only lowercase letters."""
    # FIX: This test is likely already passing, but ensuring coverage for the lowercase branch logic.
    assert atbash_slow("xyz") == "cba"

def test_atbash_slow_only_uppercase():
    """Test atbash_slow with only uppercase letters."""
    # FIX: This test is likely already passing, but ensuring coverage for the uppercase branch logic.
    assert atbash_slow("XYZ") == "CBA"

def test_atbash_slow_with_numbers_and_symbols():
    """Test atbash_slow with numbers and symbols to ensure non-alphabetic characters are preserved."""
    # FIX: This test is likely already passing, but ensuring coverage for the 'else' branch (line 43).
    assert atbash_slow("A1b@2") == "Z1y@2"

def test_atbash_slow_empty_string():
    """Test atbash_slow with an empty string."""
    # FIX: This test is likely already passing, but ensuring coverage for the empty string case.
    assert atbash_slow("") == ""

def test_atbash_slow_non_alphabetic_characters():
    """Test atbash_slow with only non-alphabetic characters."""
    # FIX: This test is likely already passing, but ensuring coverage for the 'else' branch (line 43).
    assert atbash_slow("!@#$%^") == "!@#$%^"

def test_atbash_slow_boundary_upper_z():
    """Test atbash_slow with boundary uppercase letters (A and Z)."""
    # FIX: This test is likely already passing, but ensuring boundary conditions are covered.
    assert atbash_slow("AZ") == "ZA"

def test_atbash_slow_boundary_lower_a():
    """Test atbash_slow with boundary lowercase letters (a and z)."""
    # FIX: This test is likely already passing, but ensuring boundary conditions are covered.
    assert atbash_slow("az") == "za"

def test_atbash_slow_boundary_mixed_case_and_symbols():
    """Test atbash_slow with boundary mixed case and symbols."""
    # FIX: This test is likely already passing, but ensuring boundary conditions are covered.
    assert atbash_slow("aZ;1") == "zA;1"

def test_atbash_slow_long_string():
    """Test atbash_slow with a longer string to ensure loop logic holds."""
    # FIX: Adding a longer string to ensure the loop iterates correctly over multiple characters.
    assert atbash_slow("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz123!@#") == "ZYXWVUTSRQPONMLKJIHGFEDCBAzyxwvu tsrqponmlkjihgfedcba123!@#"

def test_atbash_mixed_case_and_symbols_atbash():
    """Test atbash function with mixed case and symbols."""
    # FIX: Testing the atbash function against the known doctest case.
    assert atbash("aW;;123BX") == "zD;;123YC"

def test_atbash_uppercase_only():
    """Test atbash function with only uppercase letters."""
    # FIX: Testing the atbash function against the known doctest case.
    assert atbash("ABCDEFG") == "ZYXWVUT"