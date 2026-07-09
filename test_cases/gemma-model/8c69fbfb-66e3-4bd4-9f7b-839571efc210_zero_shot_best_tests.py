import pytest
from source_module import domain_name_1, domain_name_2

def test_domain_name_1_standard_http_with_www():
    """Test domain_name_1 with a standard URL including 'www'."""
    url = "http://www.zombie-bites.com"
    expected = "zombie-bites"
    assert domain_name_1(url) == expected

def test_domain_name_1_standard_http_without_www():
    """Test domain_name_1 with a standard URL without 'www'."""
    url = "http://github.com/SaadBenn"
    expected = "github"
    assert domain_name_1(url) == expected

def test_domain_name_1_https_with_www():
    """Test domain_name_1 with an HTTPS URL including 'www'."""
    url = "https://www.cnet.com"
    expected = "cnet"
    assert domain_name_1(url) == expected

def test_domain_name_1_long_domain():
    """Test domain_name_1 with a longer domain name."""
    url = "http://long-domain-name.net"
    expected = "long-domain-name"
    assert domain_name_1(url) == expected

def test_domain_name_1_domain_with_multiple_dots():
    """Test domain_name_1 with a domain having multiple subdomains (though logic might be simplified)."""
    # Based on logic: full_domain_name.split('.') -> ['long-domain-name', 'net']
    url = "http://sub.domain.co.uk"
    # actual_domain = ['sub', 'domain', 'co', 'uk']. len > 2, returns actual_domain[1] which is 'domain'
    expected = "domain"
    assert domain_name_1(url) == expected

def test_domain_name_1_edge_case_only_tld():
    """Test domain_name_1 with a URL that only has a TLD (e.g., http://.com)."""
    # full_domain_name = ".com"
    # actual_domain = ['', 'com']. len is 2. Returns actual_domain[0] which is ''
    url = "http://.com"
    expected = ""
    assert domain_name_1(url) == expected

def test_domain_name_2_standard_http_with_www():
    """Test domain_name_2 with a standard URL including 'www.'."""
    url = "http://www.zombie-bites.com"
    expected = "zombie-bites"
    assert domain_name_2(url) == expected

def test_domain_name_2_standard_http_without_www():
    """Test domain_name_2 with a standard URL without 'www.'."""
    url = "http://github.com/SaadBenn"
    # split("//")[-1] -> "github.com/SaadBenn"
    # split("www.")[-1] -> "github.com/SaadBenn" (no change)
    # split(".")[0] -> "github"
    expected = "github"
    assert domain_name_2(url) == expected

def test_domain_name_2_https_with_www():
    """Test domain_name_2 with an HTTPS URL including 'www.'."""
    url = "https://www.cnet.com"
    # split("//")[-1] -> "www.cnet.com"
    # split("www.")[-1] -> "cnet.com"
    # split(".")[0] -> "cnet"
    expected = "cnet"
    assert domain_name_2(url) == expected

def test_domain_name_2_edge_case_no_www():
    """Test domain_name_2 with an HTTPS URL without 'www.'."""
    url = "https://google.com"
    # split("//")[-1] -> "google.com"
    # split("www.")[-1] -> "google.com" (no change)
    # split(".")[0] -> "google"
    expected = "google"
    assert domain_name_2(url) == expected