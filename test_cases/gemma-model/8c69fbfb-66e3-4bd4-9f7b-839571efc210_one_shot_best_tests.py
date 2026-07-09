import pytest
from source_module import domain_name_1, domain_name_2

def test_domain_name_1_standard_http():
    """Test domain_name_1 with a standard http URL."""
    assert domain_name_1("http://github.com/SaadBenn") == "github"

def test_domain_name_1_www_present():
    """Test domain_name_1 when 'www' is present in the URL."""
    assert domain_name_1("http://www.zombie-bites.com") == "zombie-bites"

def test_domain_name_1_https_present():
    """Test domain_name_1 with an https URL."""
    # Based on logic: url.split('//')[-1] -> "www.cnet.com" -> split('.') -> ['www', 'cnet', 'com']. len > 2 is true. Returns actual_domain[1] which is 'cnet'.
    assert domain_name_1("https://www.cnet.com") == "cnet"

def test_domain_name_1_no_www():
    """Test domain_name_1 when 'www' is not present."""
    # Based on logic: url.split('//')[-1] -> "example.org" -> split('.') -> ['example', 'org']. len > 2 is false. Returns actual_domain[0] which is 'example'.
    assert domain_name_1("http://example.org") == "example"

def test_domain_name_1_simple_domain():
    """Test domain_name_1 with a simple domain."""
    assert domain_name_1("http://localhost") == "localhost"

def test_domain_name_2_standard_case():
    """Test domain_name_2 with a standard URL format."""
    # url.split("//")[-1] -> "www.zombie-bites.com" -> split("www.")[-1] -> "zombie-bites.com" -> split(".")[0] -> "zombie-bites"
    assert domain_name_2("http://www.zombie-bites.com") == "zombie-bites"

def test_domain_name_2_no_www_case():
    """Test domain_name_2 when 'www.' is not present."""
    # url.split("//")[-1] -> "github.com/SaadBenn" -> split("www.")[-1] -> "github.com/SaadBenn" (no change) -> split(".")[0] -> "github"
    assert domain_name_2("http://github.com/SaadBenn") == "github"

def test_domain_name_2_https_case():
    """Test domain_name_2 with an https URL."""
    # url.split("//")[-1] -> "www.cnet.com" -> split("www.")[-1] -> "cnet.com" -> split(".")[0] -> "cnet"
    assert domain_name_2("https://www.cnet.com") == "cnet"

def test_domain_name_2_edge_case_no_protocol():
    """Test domain_name_2 with a URL missing the protocol prefix (though input implies protocol presence)."""
    # If input is just "example.com"
    # url.split("//") will return ['example.com'] if "//" is not found. [-1] is "example.com"
    # "example.com".split("www.")[-1] is "example.com"
    # "example.com".split(".")[0] is "example"
    assert domain_name_2("example.com") == "example"

def test_domain_name_2_edge_case_only_www():
    """Test domain_name_2 when the URL is just 'www'."""
    # url.split("//")[-1] -> "www" -> split("www.")[-1] -> "" (empty string) -> split(".")[0] -> ""
    assert domain_name_2("http://www.") == ""