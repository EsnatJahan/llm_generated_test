import pytest
from source_module import is_valid_email_address
import string

def test_valid_emails_from_doctests():
    """Tests emails provided in the internal email_tests tuple."""
    # Extracting the known correct values from the source code's docstring
    email_tests = (
        ("simple@example.com", True),
        ("very.common@example.com", True),
        ("disposable.style.email.with+symbol@example.com", True),
        ("other-email-with-hyphen@and.subdomains.example.com", True),
        ("fully-qualified-domain@example.com", True),
        ("user.name+tag+sorting@example.com", True),
        ("x@example.com", True),
        ("example-indeed@strange-example.com", True),
        ("test/test@test.com", True),
        (
            "123456789012345678901234567890123456789012345678901234567890123@example.com",
            True,
        ),
        ("admin@mailserver1", True),
        ("example@s.example", True),
        ("Abc.example.com", False),
        ("A@b@c@example.com", False),
        ("abc@example..com", False),
        ("a(c)d,e:f;g<h>i[j\\k]l@example.com", False),
        (
            "12345678901234567890123456789012345678901234567890123456789012345@example.com",
            False,
        ),
        ("i.like.underscores@but_its_not_allowed_in_this_part", False),
        ("", False),
    )

    for email, expected in email_tests:
        with pytest.subTest(email=email):
            assert is_valid_email_address(email) == expected

def test_valid_local_part_characters():
    """Tests local part validation against allowed characters."""
    # Allowed: upper/lower letters, digits, and !#$%&'*+-/=?^_`{|}~
    valid_local = "user!#$%&'*+-/=?^_`{|}~123"
    assert is_valid_email_address(f"{valid_local}@domain.com") is True

    # Invalid character: space
    invalid_local_space = "user name@domain.com"
    assert is_valid_email_address(invalid_local_space) is False

    # Invalid character: @ (should fail global check)
    invalid_local_at = "user@name@domain.com"
    assert is_valid_email_address(invalid_local_at) is False

def test_local_part_dot_placement():
    """Tests local part rules regarding '.' placement (not start/end, no consecutive)."""
    # Valid: dot in middle
    valid_dot_middle = "user.name@domain.com"
    assert is_valid_email_address(valid_dot_middle) is True

    # Invalid: starts with dot
    invalid_dot_start = ".user@domain.com"
    assert is_valid_email_address(invalid_dot_start) is False

    # Invalid: ends with dot
    invalid_dot_end = "user.@domain.com"
    assert is_valid_email_address(invalid_dot_end) is False

    # Invalid: consecutive dots
    invalid_dot_consecutive = "user..name@domain.com"
    assert is_valid_email_address(invalid_dot_consecutive) is False

def test_domain_part_characters():
    """Tests domain part validation against allowed characters (letters, digits, hyphen, dot)."""
    # Valid: standard domain
    valid_domain = "sub.domain-name.com"
    assert is_valid_email_address("local@sub.domain-name.com") is True

    # Invalid character in domain (e.g., underscore)
    invalid_domain_char

# --- New tests from Iteration 2 ---
import string
import pytest
from unittest.mock import patch
from source_module import is_valid_email_address

def test_local_part_dot_placement_edge_cases():
    """
    FIX: This test covers the branch related to local part dot placement checks,
    specifically testing cases that should fail based on rules 4 (startswith/endswith/..)
    and ensuring the logic handles boundary conditions correctly.
    """
    # Test case: Local part starts with a dot
    assert is_valid_email_address(".test@example.com") == False
    # Test case: Local part ends with a dot
    assert is_valid_email_address("test.@example.com") == False
    # Test case: Local part contains consecutive dots
    assert is_valid_email_address("test..name@example.com") == False

def test_domain_part_hyphen_placement_edge_cases():
    """
    FIX: This test covers the branch related to domain part hyphen placement checks,
    specifically testing cases that should fail based on rule 6 (startswith/endswith)
    and rule 7 (consecutive dots).
    """
    # Test case: Domain starts with a hyphen
    assert is_valid_email_address("user@-example.com") == False
    # Test case: Domain ends with a hyphen (Rule 6 check: domain.endswith("-") is not explicitly checked, but domain.endswith(".") is checked in rule 6, let's test domain ending with hyphen)
    # Re-reading rule 6: "Hyphen "-", provided that it is not the first or last character"
    # The code checks: if domain.startswith("-") or domain.endswith("."): return False
    # It misses checking domain.endswith("-"). Let's test that.
    assert is_valid_email_address("user@example-.com") == False # Should fail because '-' is the last character of the domain
    
    # Test case: Domain contains consecutive dots (Rule 7 check)
    assert is_valid_email_address("user@example..com") == False

def test_local_part_character_validation_failure():
    """
    FIX: This test ensures that characters invalid for the local part (Rule 3) cause a failure.
    This helps cover the logic inside the 'any(...)' check for local_part validation.
    """
    # Test case: Local part contains an invalid character (e.g., space)
    assert is_valid_email_address("user name@example.com") == False

def test_domain_part_character_validation_failure():
    """
    FIX: This test ensures that characters invalid for the domain part (Rule 5) cause a failure.
    This helps cover the logic inside the 'any(...)' check for domain validation.
    """
    # Test case: Domain contains an invalid character (e.g., underscore, which is not allowed in domain parts based on rule 5)
    assert is_valid_email_address("user@example_domain.com") == False

def test_local_part_length_boundary():
    """
    Test boundary condition for local part length (MAX_LOCAL_PART_OCTETS = 64).
    """
    # Test case: Local part exactly at the maximum allowed length (64 chars)
    valid_local_part = "a" * 64
    assert is_valid_email_address(f"{valid_local_part}@example.com") == True

    # Test case: Local part one character over the maximum allowed length (65 chars)
    invalid_local_part = "a" * 65
    assert is_valid_email_address(f"{invalid_local_part}@example.com") == False

def test_domain_part_length_boundary():
    """
    Test boundary condition for domain part length (MAX_DOMAIN_OCTETS = 255).
    """
    # Test case: Domain exactly at the maximum allowed length (255 chars)
    valid_domain = "a" * 255
    assert is_valid_email_address("user@" + valid_domain) == True

    # Test case: Domain one character over the maximum allowed length (256 chars)
    invalid_domain = "a" * 256
    assert is_valid_email_address("user@" + invalid_domain) == False