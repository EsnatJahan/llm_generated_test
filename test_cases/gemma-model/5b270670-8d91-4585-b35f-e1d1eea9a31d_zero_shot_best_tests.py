import pytest
from source_module import strong_password

def test_password_already_strong():
    """Test case where the password already meets all criteria and length requirement."""
    # Length 6, contains digit, lower, upper, and special character
    n = 6
    password = "Ab1!abc"
    # Expected: 0 errors, max(0, 6-6) = 0
    assert strong_password(n, password) == 0

def test_password_too_short_only_length_needed():
    """Test case where the password is short but meets character requirements."""
    # Length 5, but all character requirements are met. Needs 1 char for length.
    n = 5
    password = "Ab1!"
    # Character checks: digit (1), lower (a), upper (A), special (!) -> 0 errors
    # Length check: max(0, 6 - 5) = 1
    assert strong_password(n, password) == 1

def test_password_missing_digit():
    """Test case missing a digit. Should require 1 addition for digit."""
    n = 6
    password = "Abcdef"  # Missing digit
    # Character checks: digit (False -> +1), lower (True), upper (True), special (False -> +1)
    # count_error = 2. max(2, 6-6) = 2.
    assert strong_password(n, password) == 2

def test_password_missing_lower_case():
    """Test case missing a lowercase character. Should require 1 addition for lower."""
    n = 6
    password = "ABC1!DEF"  # Missing lowercase
    # Character checks: digit (True), lower (False -> +1), upper (True), special (True)
    # count_error = 1. max(1, 6-6) = 1.
    assert strong_password(n, password) == 1

def test_password_missing_upper_case():
    """Test case missing an uppercase character. Should require 1 addition for upper."""
    n = 6
    password = "abc1!def"  # Missing uppercase
    # Character checks: digit (True), lower (True), upper (False -> +1), special (True)
    # count_error = 1. max(1, 6-6) = 1.
    assert strong_password(n, password) == 1

def test_password_missing_special_character():
    """Test case missing a special character. Should require 1 addition for special."""
    n = 6
    password = "Abc1def"  # Missing special character
    # Character checks: digit (True), lower (True), upper (True), special (False -> +1)
    # count_error = 1. max(1, 6-6) = 1.
    assert strong_password(n, password) == 1

def test_password_missing_all_character_types():
    """Test case missing all character types. Should require 4 additions for characters."""
    n = 6
    password = "111111"  # Only digits
    # Character checks: digit (True), lower (False -> +1), upper (False -> +1), special (False -> +1)
    # count_error = 3. max(3, 6-6) = 3.
    assert strong_password(n, password) == 3

def test_password_missing_all_character_types_and_too_short():
    """Test case missing all character types and being too short."""
    n = 3
    password = "123"  # Only digits, length 3
    # Character checks: digit (True), lower (False -> +1), upper (False -> +1), special (False -> +1)
    # count_error = 3. Length check: max(3, 6-3) = 3.
    assert strong_password(n, password) == 3

def test_sample_input_1():
    """Test case based on Sample Input 1: strong_password(3,"Ab1") -> Output: 3"""
    n = 3
    password = "Ab1"
    # Character checks: digit (True), lower (True), upper (True), special (False -> +1)
    # count_error = 1. Length check: max(1, 6