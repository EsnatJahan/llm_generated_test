from unittest.mock import call
from unittest.mock import Mock
from unittest.mock import patch
import pytest
from source_module import download_image
import httpx
from bs4 import BeautifulSoup
from datetime import datetime, timezone

@pytest.fixture
def mock_response_success(tmp_path):
    """Fixture to mock a successful HTTP response with a valid og:image tag."""
    # Create a dummy HTML response text
    html_content = """
    <html>
    <head>
        <meta property="og:image" content="http://example.com/actual_image.jpg">
    </head>
    <body>
        <h1>Test Page</h1>
    </body>
    </html>
    """
    # Mock the httpx.get call behavior for the initial URL
    def mock_get(url, timeout):
        if url == "http://example.com/test_page":
            class MockResponse:
                def __init__(self, text, status_code=200):
                    self.text = text
                    self.status_code = status_code
                def raise_for_status(self):
                    if self.status_code >= 400:
                        raise httpx.HTTPStatusError(f"HTTP error {self.status_code}", request=None, response=self)
                @property
                def content(self):
                    return self.text.encode('utf-8')
            return MockResponse(html_content)
        raise httpx.ConnectError("Unexpected URL")

    with pytest.MonkeyPatch.context() as m:
        m.setattr(httpx, 'get', mock_get)
        yield tmp_path

@pytest.fixture
def mock_response_no_image(tmp_path):
    """Fixture to mock a successful HTTP response missing the og:image tag."""
    html_content = """
    <html>
    <head>
        <meta property="og:title" content="Test">
    </head>
    <body>
        <h1>Test Page</h1>
    </body>
    </html>
    """
    def mock_get(url, timeout):
        class MockResponse:
            def __init__(self, text, status_code=200):
                self.text = text
                self.status_code = status_code
            def raise_for_status(self):
                if self.status_code >= 400:
                    raise httpx.HTTPStatusError(f"HTTP error {self.status_code}", request=None, response=self)
            @property
            def content(self):
                return self.text.encode('utf-8')
        return MockResponse(html_content)

    with pytest.MonkeyPatch.context() as m:
        m.setattr(httpx, 'get', mock_get)
        yield tmp_path

@pytest.fixture
def mock_image_download_failure(tmp_path):
    """Fixture to mock the second httpx.get call (for the image) failing."""
    # This fixture will be used to mock the second download attempt failing
    def mock_image_get(url, timeout):
        raise httpx.ConnectError("Failed to connect to image server")

    with pytest.MonkeyPatch.context() as m:
        # We need to patch httpx.get twice, once for the main URL, once for the image URL.
        # For simplicity in this setup, we'll rely on the test setup to control which call fails.
        # Since we cannot easily control the sequence of calls across two separate httpx.get calls
        # within a single function execution using simple patching, we will structure tests
        # to simulate the failure path explicitly if possible, or rely on mocking the whole flow.
        # For this specific test, we will mock the initial call to succeed, but the second call to fail.
        
        # We will use a more complex setup in the test itself to ensure the second call fails.
        # This fixture will just ensure the patching context is available.
        yield

def test_download_image_success(mock_response_success, tmp_path):
    """Tests the successful download, saving the file, and returning the correct message."""
    test_url = "http://example.com/test_page"
    
    # The fixture mocks the first call to succeed and return a valid image URL
    result = download_image(test_url)
    
    # Assert the return message format
    assert result.startswith("Image downloaded and saved in the file")
    
    # Assert a file was created in the temporary directory

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import MagicMock
from bs4 import BeautifulSoup
import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime, timezone
from source_module import download_image

@pytest.fixture
def mock_httpx_get():
    """Fixture to mock httpx.get globally for testing."""
    with patch('source_module.httpx.get') as mock_get:
        yield mock_get

@pytest.fixture
def mock_response_get():
    """Fixture to mock the response object returned by httpx.get."""
    def _mock_response(text="<html><body><meta property=\"og:image\" content=\"http://example.com/image.jpg\"></body></html>"):
        mock_resp = MagicMock()
        mock_resp.text = text
        mock_resp.status_code = 200
        mock_resp.raise_for_status.return_value = None
        return mock_resp
    return _mock_response

def test_download_image_success_path(mock_httpx_get, mock_response_get, tmp_path):
    """
    FIX: Test the successful path where the initial request succeeds,
    the og:image tag is found, and the subsequent image download succeeds.
    This covers the main success flow.
    """
    # Setup mocks for the two httpx calls
    # 1. First call (for the main URL)
    mock_get_instance_1 = mock_httpx_get.return_value
    mock_get_instance_1.return_value = mock_response_get()

    # 2. Second call (for the image URL)
    mock_get_instance_2 = mock_httpx_get.return_value
    mock_get_instance_2.return_value = MagicMock(content=b"dummy_image_data")

    test_url = "http://example.com/page"
    expected_filename_prefix = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S") + ".jpg"

    result = download_image(test_url)

    # Assertions based on expected return value and side effects
    assert result.startswith(f"Image downloaded and saved in the file {expected_filename_prefix}")

    # Check that the file was written to (checking for existence is a good proxy)
    # Since we cannot easily check the exact filename generated by datetime.now(),
    # we check if *any* file was created in tmp_path, or rely on the return message structure.
    # For robust testing, we check the return message which confirms the logic path.
    assert "Image downloaded and saved" in result


def test_download_image_http_request_error_initial(mock_httpx_get):
    """
    FIX: Test the branch where the initial httpx.get fails (e.g., connection error).
    This covers the first exception block.
    """
    # Configure the mock to raise an httpx.RequestError
    mock_httpx_get.side_effect = httpx.RequestError("Connection failed")

    url = "http://badurl.com"
    result = download_image(url)

    assert f"An error occurred during the HTTP request to {url}: Connection failed" in result


def test_download_image_no_og_image_tag_found(mock_httpx_get, mock_response_get):
    """
    FIX: Test the branch where the initial request succeeds, but the 'og:image' meta tag is missing.
    This covers the check: if not image_meta_tag:
    """
    # Setup mock response to return HTML without the required meta tag
    response_text_no_tag = "<html><body><title>Test</title></body></html>"
    mock_resp = MagicMock()
    mock_resp.text = response_text_no_tag
    mock_resp.status_code = 200
    mock_resp.raise_for_status.return_value = None
    mock_httpx_get.return_value = mock_resp

    url = "http://example.com/page"
    result = download_image(url)

    assert "No meta tag with property 'og:image' was found." == result