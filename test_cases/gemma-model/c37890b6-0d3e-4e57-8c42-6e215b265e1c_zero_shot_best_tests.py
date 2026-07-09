from unittest.mock import call
from unittest.mock import Mock
from unittest.mock import MagicMock
import pytest
from datetime import datetime, timezone
import httpx
from bs4 import BeautifulSoup
from unittest.mock import patch, MagicMock

from source_module import download_image

@pytest.fixture
def mock_httpx_get():
    """Fixture to mock httpx.get for testing."""
    with patch('source_module.httpx.get') as mock_get:
        yield mock_get

@pytest.fixture
def mock_response():
    """Fixture to create a mock httpx response object."""
    mock_resp = MagicMock()
    mock_resp.text = "<html><body><meta property=\"og:image\" content=\"http://example.com/image.jpg\"></body></html>"
    mock_resp.status_code = 200
    mock_resp.raise_for_status.return_value = None
    return mock_resp

@pytest.fixture
def mock_image_download_success(mock_httpx_get):
    """Fixture to mock successful image download."""
    # Setup the first call (for the main URL)
    mock_httpx_get.side_effect = [
        MagicMock(status_code=200, text="<html>...og:image...</html>"),  # First call (main URL)
        MagicMock(content=b"dummy_image_data")                         # Second call (image URL)
    ]
    return mock_httpx_get

def test_download_image_success(mock_image_download_success, tmp_path):
    """
    Tests the successful path where both HTTP requests succeed and the image is saved.
    Mocks the time to ensure deterministic file naming for testing purposes.
    """
    test_url = "http://example.com/page"
    image_url = "http://example.com/image.jpg"
    
    # Mock datetime.now to ensure a predictable filename for testing
    fixed_time = datetime(2023, 10, 27, 10, 30, 0, tzinfo=timezone.utc)
    with patch('source_module.datetime') as mock_dt:
        mock_dt.now.return_value = fixed_time
        
        # Mock file operations to prevent actual file writing during test
        with patch('builtins.open', new_callable=MagicMock) as mock_file:
            result = download_image(test_url)

            # Assertions on return value
            expected_filename_prefix = "2023-10-27_10-30-00.jpg"
            assert result == f"Image downloaded and saved in the file {expected_filename_prefix}"

            # Assertions on HTTP calls
            assert mock_image_download_success.call_count == 2
            
            # Check the first request (main page)
            mock_image_download_success.assert_any_call(test_url, timeout=10)
            
            # Check the second request (image download)
            mock_image_download_success.assert_any_call(image_url, timeout=10)
            
            # Check file writing
            mock_file.assert_called_once_with(pytest.path.join(tmp_path, f"{expected_filename_prefix}"), "wb")


def test_download_image_http_request_error_on_initial_request(mock_httpx_get):
    """
    Tests the scenario where the initial request to the main URL fails (e.g., 404, connection error).
    """
    test_url = "http://nonexistent.com"
    error_message = "Connection timed out"
    
    # Configure httpx.get to raise an exception on the first call
    mock_httpx_get.side_effect = httpx.ConnectError(error_message)

    result = download_image(test_url)
    
    expected_error = f"An error occurred during the HTTP request to {test_url}: {httpx.ConnectError(error_message)!r}"
    assert result == expected_error


def test_download_image_no_og_image_tag(mock_response):
    """
    Tests the case where the response is successful but lacks the 'og:image' meta tag.
    """
    test_url = "http://example.com/no_image"
    
    # Configure mock_response to return HTML without the required meta tag