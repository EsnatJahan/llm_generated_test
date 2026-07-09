import pytest
from source_module import is_ip_v4_address_valid

def test_is_ip_v4_valid_standard_valid():
    """Tests a standard, valid IPv4 address."""
    assert is_ip_v4_address_valid("192.168.0.23") is True

def test_is_ip_v4_valid_boundary_min_max():
    """Tests valid IP addresses at the boundaries (0.0.0.0 and 255.255.255.255)."""
    assert is_ip_v4_address_valid("0.0.0.0") is True
    # Test the maximum valid IP address
    assert is_ip_v4_address_valid("255.255.255.255") is True

def test_is_ip_v4_valid_middle_range():
    """Tests a valid IP address in the middle range."""
    assert is_ip_v4_address_valid("172.100.0.8") is True

def test_is_ip_v4_invalid_octet_out_of_range_high():
    """Tests an invalid IP where one octet exceeds 255."""
    assert is_ip_v4_address_valid("192.256.15.8") is False
    assert is_ip_v4_address_valid("255.256.0.256") is False

def test_is_ip_v4_invalid_octet_out_of_range_low():
    """Tests an invalid IP where an octet is negative (handled by isdigit check implicitly, but testing boundary logic)."""
    # Although the code checks for isdigit(), testing a negative sign explicitly ensures robustness if input handling was different.
    # Based on the implementation, "-3" will fail isdigit(), which is correct.
    assert is_ip_v4_address_valid("1.2.-3.4") is False

def test_is_ip_v4_invalid_non_digit_characters():
    """Tests an IP containing non-digit characters (letters)."""
    assert is_ip_v4_address_valid("1.2.A.4") is False

def test_is_ip_v4_invalid_too_many_octets():
    """Tests an input string with more than four octets."""
    assert is_ip_v4_address_valid("1.2.3.4.5") is False

def test_is_ip_v4_invalid_too_few_octets():
    """Tests an input string with fewer than four octets."""
    assert is_ip_v4_address_valid("1.2.3") is False

def test_is_ip_v4_invalid_trailing_dot():
    """Tests an IP ending with a dot."""
    assert is_ip_v4_address_valid("1.2.3.") is False

def test_is_ip_v4_invalid_leading_dot():
    """Tests an IP starting with a dot (results in an empty first octet)."""
    assert is_ip_v4_address_valid(".1.2.3") is False

def test_is_ip_v4_invalid_leading_dot_and_non_digit():
    """Tests an IP starting with a dot and containing non-digits."""
    assert is_ip_v4_address_valid(".1.2.A") is False

def test_is_ip_v4_invalid_leading_zero_in_octet():
    """Tests an IP where an octet has a leading zero but is not just '0' (e.g., '05')."""
    # The implementation checks: if len(str(number)) != len(octet): return False
    # For "1.2.3.05", octet="05", number=5. len("5")=1, len("05")=2. This should fail.
    assert is_ip_v4_address_valid("1.2.3.05") is False

def test_is_ip_v4_invalid_non_integer_octet():
    """Tests an IP where an octet contains non-digit characters."""
    assert is_ip_v4_address_valid("1.2.3.4a") is False