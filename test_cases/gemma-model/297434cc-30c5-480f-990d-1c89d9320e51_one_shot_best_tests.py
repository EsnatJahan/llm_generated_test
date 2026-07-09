from unittest.mock import Mock
from unittest.mock import patch
import pytest
import httpx
from bs4 import BeautifulSoup
from source_module import get_citation

@pytest.fixture
def mock_httpx_get(mocker):
    """Fixture to mock httpx.get to return a predefined response content."""
    mock_response = httpx.Response(
        content="<html><body><div class=\"gs_ri\"><div class=\"gs_fl\"><a href=\"http://example.com/citation1\">Citation 1</a><a href=\"http://example.com/citation2\">Citation 2</a><a href=\"http://example.com/citation3\">Citation 3</a></div></div></body></html>",
        status_code=200
    )
    mocker.patch("httpx.get", return_value=mock_response)
    return mock_response

def test_get_citation_successful_extraction(mock_httpx_get):
    """
    Tests if get_citation correctly extracts the third anchor text
    from the mocked HTML structure.
    """
    base_url = "http://example.com/scholar"
    params = {"title": "Test Title", "year": "2023", "volume": "1", "pages": "1-10"}
    
    # Expected result is the text of the third anchor tag: "Citation 3"
    expected_citation = "Citation 3"
    
    result = get_citation(base_url, params)
    assert result == expected_citation

def test_get_citation_empty_result_handling(mocker):
    """
    Tests the scenario where the structure might be missing expected elements,
    leading to an IndexError if the structure is not as expected.
    We mock a response that lacks the required structure.
    """
    # Mock response with content that doesn't contain the expected nested structure
    mock_response = httpx.Response(
        content="<html><body><div>No citation div found</div></body></html>",
        status_code=200
    )
    mocker.patch("httpx.get", return_value=mock_response)
    
    base_url = "http://example.com/scholar"
    params = {}
    
    # Based on the source code: anchors = div.find("div", attrs={"class": "gs_fl"}).find_all("a")
    # If div.find("div", attrs={"class": "gs_fl"}) returns None, .find_all("a") will raise an AttributeError.
    # If div.find("div", attrs={"class": "gs_fl"}) returns a div without <a> tags, find_all returns [].
    # If anchors is empty, accessing anchors[2] will raise an IndexError.
    
    with pytest.raises(IndexError):
        get_citation(base_url, params)

def test_get_citation_http_error(mocker):
    """
    Tests behavior when httpx.get fails (e.g., connection error or bad status code).
    httpx.get will raise an exception if the request fails, which is not caught
    in the original function, so we expect the exception to propagate.
    """
    # Mock httpx.get to raise an httpx.HTTPStatusError
    mocker.patch("httpx.get", side_effect=httpx.HTTPStatusError("404 Not Found", request=None, response=None))
    
    base_url = "http://nonexistent.com"
    params = {}
    
    with pytest.raises(httpx.HTTPStatusError):
        get_citation(base_url, params)

def test_get_citation_timeout_error(mocker):
    """
    Tests behavior when httpx.get times out.
    """
    # Mock httpx.get to raise a Timeout exception
    mocker.patch("httpx.get", side_effect=httpx.TimeoutException("Request timed out"))
    
    base_url = "http://slowserver.com"
    params = {}
    
    with pytest.raises(httpx.TimeoutException):
        get_citation(base_url, params)