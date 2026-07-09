import pytest
from source_module import strong_password

def test_strong_password_already_strong():
    """Test case where the password is already strong and length is sufficient."""
    # Password: "Ab1!" (Length 4, needs 2 more for length, but all criteria met)
    # Length check: 4 < 6, so needs 2 additions for length.
    # Criteria check: digit (1), lower (A), upper (A), special (!) -> All met.
    # Expected: max(0, 6 - 4) = 2
    assert strong_password(4, "Ab1!") == 2

def test_strong_password_minimum_length_violation():
    """Test case where the password fails criteria but length is sufficient."""
    # Password: "abc" (Length 3). Fails digit, upper, special. Needs 3 additions for criteria.
    # Expected: max(3, 6 - 3) = 3
    assert strong_password(3, "abc") == 3

def test_strong_password_missing_digit():
    """Test case missing a digit, length is sufficient."""
    # Password: "Abcde" (Length 5). Missing digit and special char. Needs 2 additions for criteria.
    # Expected: max(2, 6 - 5) = 2
    assert strong_password(5, "Abcde") == 2

def test_strong_password_missing_lower_case():
    """Test case missing a lowercase character, length is sufficient."""
    # Password: "ABC1!" (Length 4). Missing lower case. Needs 1 addition for criteria.
    # Expected: max(1, 6 - 4) = 2
    assert strong_password(4, "ABC1!") == 2

def test_strong_password_missing_upper_case():
    """Test case missing an uppercase character, length is sufficient."""
    # Password: "abc1!" (Length 4). Missing upper case. Needs 1 addition for criteria.
    # Expected: max(1, 6 - 4) = 2
    assert strong_password(4, "abc1!") == 2

def test_strong_password_missing_special_char():
    """Test case missing a special character, length is sufficient."""
    # Password: "Abc1" (Length 4). Missing special char. Needs 1 addition for criteria.
    # Expected: max(1, 6 - 4) = 2
    assert strong_password(4, "Abc1") == 2

def test_strong_password_all_criteria_missing():
    """Test case where all four character types are missing."""
    # Password: "1" (Length 1). Missing lower, upper, special. Needs 3 additions for criteria.
    # Length check: 1 < 6, needs 5 additions for length.
    # Expected: max(3, 6 - 1) = 5
    assert strong_password(1, "1") == 5

def test_strong_password_sample_1():
    """Test case based on Sample Input 1: strong_password(3,"Ab1") -> Output: 3"""
    # Password: "Ab1" (Length 3). Has upper, lower, digit. Missing special char.
    # Criteria errors: 1 (special char missing).
    # Length error: 6 - 3 = 3.
    # Expected: max(1, 3) = 3
    assert strong_password(3, "Ab1") == 3

def test_strong_password_sample_2():
    """Test case based on Sample Input 2: strong_password(11,"#Algorithms") -> Output: 1"""
    # Password: "#Algorithms" (Length 11). Has lower, upper, special, digit. All criteria met.
    # Criteria errors: 0.
    # Length error: max(0, 6 - 11) = 0.
    # Expected: max(0, 6 - 11) = 0. Wait, the sample output says 1. Let's re-read the logic.
    # The provided code logic:
    # count_error = 0
    # 1. isdigit(): True -> count_error remains 0
    # 2. islower(): True -> count_error remains 0
    # 3. isupper(): True -> count_error remains 0
    #