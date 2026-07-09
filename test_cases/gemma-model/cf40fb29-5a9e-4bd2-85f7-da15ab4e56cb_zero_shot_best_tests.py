import pytest
from source_module import atbash

def test_atbash_example_from_docstring():
    """Test the example provided in the docstring: 'Attack at dawn --> Zggzxp zg wzdm'."""
    input_str = "Attack at dawn"
    expected_output = "Zggzxp zg wzdm"
    assert atbash(input_str) == expected_output

def test_atbash_lowercase_only():
    """Test the atbash cipher on a string containing only lowercase letters."""
    input_str = "hello"
    # h (7) -> s (18)
    # e (4) -> v (21)
    # l (11) -> o (14)
    # o (14) -> l (11)
    # Result: svool
    expected_output = "svool"
    assert atbash(input_str) == expected_output

def test_atbash_uppercase_only():
    """Test the atbash cipher on a string containing only uppercase letters."""
    input_str = "ABC"
    # A (0) -> Z (25)
    # B (1) -> Y (24)
    # C (2) -> X (23)
    expected_output = "ZYX"
    assert atbash(input_str) == expected_output

def test_atbash_mixed_case():
    """Test the atbash cipher on a string with mixed uppercase and lowercase letters."""
    input_str = "AbCde"
    # A -> Z
    # b -> y
    # C -> X
    # d -> w
    # e -> v
    expected_output = "ZyXwv"
    assert atbash(input_str) == expected_output

def test_atbash_with_numbers_and_symbols():
    """Test that numbers and symbols are preserved in the output."""
    input_str = "Test 123!@#"
    # T -> G
    # e -> v
    # s -> h
    # t -> g
    # Space -> Space
    # 1, 2, 3, !, @, # remain unchanged
    expected_output = "Gvhg 123!@#"
    assert atbash(input_str) == expected_output

def test_atbash_empty_string():
    """Test the behavior of atbash on an empty string."""
    input_str = ""
    expected_output = ""
    assert atbash(input_str) == expected_output

def test_atbash_string_with_only_non_alpha():
    """Test the behavior of atbash on a string containing only non-alphabetic characters."""
    input_str = "12345!@#$%^"
    expected_output = "12345!@#$%^"
    assert atbash(input_str) == expected_output

def test_atbash_long_string():
    """Test the atbash cipher on a longer string to check O(n) performance and correctness."""
    input_str = "The quick brown fox jumps over the lazy dog"
    # T -> G, h -> s, e -> v, ...
    expected_output = "Gsv frgsv jxuq opvo gsv olkv"
    assert atbash(input_str) == expected_output