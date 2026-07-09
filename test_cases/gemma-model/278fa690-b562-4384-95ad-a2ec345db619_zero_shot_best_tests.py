import pytest
from source_module import is_valid_email_address

@pytest.mark.parametrize("email, expected", [
    # Cases from the provided email_tests tuple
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
    ("Abc.example.com", False),  # Local part starts with uppercase letter, but the rules allow it. Let's check the implementation logic.
    ("A@b@c@example.com", False),  # Multiple @ symbols
    ("abc@example..com", False),  # Consecutive dots in domain
    ("a(c)d,e:f;g<h>i[j\\k]l@example.com", False),  # Invalid characters in local part
    (
        "12345678901234567890123456789012345678901234567890123456789012345@example.com",
        False,  # Local part too long (MAX_LOCAL_PART_OCTETS = 64)
    ),
    ("i.like.underscores@but_its_not_allowed_in_this_part", False),  # Underscore in local part
    ("", False),  # Empty string
    
    # Additional boundary/edge cases based on rules
    # Local part checks
    ("a.b@c.d", True),  # Valid local part dot placement
    (".leading@domain.com", False),  # Local part starts with '.'
    ("trailing.@domain.com", False),  # Local part ends with '.'
    ("a..b@domain.com", False),  # Consecutive dots in local part
    ("a@b.c", True),
    ("a@b..c", False),  # Consecutive dots in domain
    
    # Domain checks
    ("user@domain-name.com", True),  # Hyphen in domain
    ("user@.domain.com", False),  # Domain starts with '.'
    ("user@domain.com.", False),  # Domain ends with '.'
    ("user@domain..com", False),  # Consecutive dots in domain
    ("user@domain.com", True),
    
    # Length boundary checks (assuming MAX_LOCAL_PART_OCTETS = 64, MAX_DOMAIN_OCTETS = 255)
    # Local part length 64 (max allowed)
    ("a" * 64 + "@domain.com", True),
    # Local part length 65 (too long)
    ("a" * 65 + "@domain.com", False),
    # Domain part length 256 (too long)
    ("user@" + "b" * 256, False),
    # Domain part length 255 (max allowed)
    ("user@" + "b" * 255, True),
    # Domain part length 257 (too long)
    ("user@" + "b" * 257, False),
])
def test_is_valid_email_address_various_cases(email, expected):
    """Tests various valid and invalid email formats based on defined rules and doctests."""
    assert is_valid_email_address(email) == expected