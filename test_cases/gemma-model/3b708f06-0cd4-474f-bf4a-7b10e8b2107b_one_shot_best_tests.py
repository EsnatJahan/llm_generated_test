import pytest
from source_module import ipv4_to_decimal, alt_ipv4_to_decimal, decimal_to_ipv4

def test_ipv4_to_decimal_normal_case_1():
    """Test ipv4_to_decimal with a standard valid IPv4 address."""
    assert ipv4_to_decimal("192.168.0.1") == 3232235521

def test_ipv4_to_decimal_normal_case_2():
    """Test ipv4_to_decimal with another standard valid IPv4 address."""
    assert ipv4_to_decimal("10.0.0.255") == 167772415

def test_ipv4_to_decimal_boundary_min_octet():
    """Test ipv4_to_decimal with an address containing 0s."""
    # 0.0.0.0 should result in 0
    assert ipv4_to_decimal("0.0.0.0") == 0

def test_ipv4_to_decimal_boundary_max_octet():
    """Test ipv4_to_decimal with an address containing 255s."""
    # 255.255.255.255 should be 4294967295 (max value for 32-bit unsigned int)
    max_ip = "255.255.255.255"
    expected_max = 4294967295
    assert ipv4_to_decimal(max_ip) == expected_max

def test_ipv4_to_decimal_invalid_format_too_few_octets():
    """Test ipv4_to_decimal raises ValueError for incorrect number of octets."""
    with pytest.raises(ValueError, match="Invalid IPv4 address format"):
        ipv4_to_decimal("192.168.1")

def test_ipv4_to_decimal_invalid_octet_too_large():
    """Test ipv4_to_decimal raises ValueError if an octet exceeds 255."""
    with pytest.raises(ValueError, match="Invalid IPv4 octet 256"):
        ipv4_to_decimal("10.0.0.256")

def test_ipv4_to_decimal_invalid_octet_negative():
    """Test ipv4_to_decimal raises ValueError if an octet is negative."""
    with pytest.raises(ValueError, match="Invalid IPv4 octet -1"):
        ipv4_to_decimal("10.-1.0.1")

def test_alt_ipv4_to_decimal_normal_case_1():
    """Test alt_ipv4_to_decimal with a standard valid IPv4 address."""
    assert alt_ipv4_to_decimal("192.168.0.1") == 3232235521

def test_alt_ipv4_to_decimal_normal_case_2():
    """Test alt_ipv4_to_decimal with another standard valid IPv4 address."""
    assert alt_ipv4_to_decimal("10.0.0.255") == 167772415

def test_alt_ipv4_to_decimal_edge_case_all_zeros():
    """Test alt_ipv4_to_decimal with all zeros."""
    assert alt_ipv4_to_decimal("0.0.0.0") == 0

def test_decimal_to_ipv4_normal_case_1():
    """Test decimal_to_ipv4 with a known valid decimal IP."""
    assert decimal_to_ipv4(3232235521) == '192.168.0.1'

def test_decimal_to_ipv4_normal_case_2():
    """Test decimal_to_ipv4 with another known valid decimal IP."""
    assert decimal_to_ipv4(167772415) == '10.0.0.255'

def test_decimal_to_ipv4_boundary_max_value():
    """Test decimal_to_ipv4 with the maximum possible 32-bit unsigned integer."""
    max_ip_dec = 4294967295