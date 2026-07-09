import pytest
from source_module import ipv4_to_decimal, alt_ipv4_to_decimal, decimal_to_ipv4

def test_ipv4_to_decimal_normal_case():
    """Test ipv4_to_decimal with a standard valid IPv4 address."""
    assert ipv4_to_decimal("192.168.0.1") == 3232235521

def test_ipv4_to_decimal_another_valid_case():
    """Test ipv4_to_decimal with another valid IPv4 address."""
    assert ipv4_to_decimal("10.0.0.255") == 167772415

def test_ipv4_to_decimal_invalid_octet_value():
    """Test ipv4_to_decimal raises ValueError for an octet greater than 255."""
    with pytest.raises(ValueError, match="Invalid IPv4 octet 256"):
        ipv4_to_decimal("10.0.0.256")

def test_ipv4_to_decimal_invalid_format_too_few_octets():
    """Test ipv4_to_decimal raises ValueError if the address does not have 4 octets."""
    with pytest.raises(ValueError, match="Invalid IPv4 address format"):
        ipv4_to_decimal("10.0.255")

def test_ipv4_to_decimal_invalid_format_too_many_octets():
    """Test ipv4_to_decimal raises ValueError if the address has more than 4 octets."""
    with pytest.raises(ValueError, match="Invalid IPv4 address format"):
        ipv4_to_decimal("1.2.3.4.5")

def test_ipv4_to_decimal_invalid_format_non_integer_octet():
    """Test ipv4_to_decimal raises ValueError if an octet is not an integer."""
    with pytest.raises(ValueError):
        ipv4_to_decimal("192.168.a.1")

def test_ipv4_to_decimal_boundary_min_octet():
    """Test ipv4_to_decimal with the minimum valid octet value (0)."""
    assert ipv4_to_decimal("0.0.0.0") == 0

def test_ipv4_to_decimal_boundary_max_octet():
    """Test ipv4_to_decimal with the maximum valid octet value (255)."""
    assert ipv4_to_decimal("255.255.255.255") == 4294967295

def test_alt_ipv4_to_decimal_normal_case():
    """Test alt_ipv4_to_decimal with a standard valid IPv4 address."""
    assert alt_ipv4_to_decimal("192.168.0.1") == 3232235521

def test_alt_ipv4_to_decimal_another_valid_case():
    """Test alt_ipv4_to_decimal with another valid IPv4 address."""
    assert alt_ipv4_to_decimal("10.0.0.255") == 167772415

def test_decimal_to_ipv4_normal_case_one():
    """Test decimal_to_ipv4 conversion for the first known value."""
    assert decimal_to_ipv4(3232235521) == '192.168.0.1'

def test_decimal_to_ipv4_normal_case_two():
    """Test decimal_to_ipv4 conversion for the second known value."""
    assert decimal_to_ipv4(167772415) == '10.0.0.255'

def test_decimal_to_ipv4_boundary_min_value():
    """Test decimal_to_ipv4 with the minimum valid IP integer value (0)."""
    assert decimal_to_ipv4(0) == '0.0.0.0'

def test_decimal_to_ipv4_boundary_max_value():
    """Test decimal_to_ipv4 with the maximum valid IP integer value (4294967295)."""