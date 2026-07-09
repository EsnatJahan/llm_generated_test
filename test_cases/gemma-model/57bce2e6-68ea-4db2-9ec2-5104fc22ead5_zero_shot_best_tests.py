from unittest.mock import Mock
import pytest
import httpx
from datetime import date
from source_module import fetch_last_half_hour, fetch_from_to

# Mocking httpx responses is necessary because the functions make external network calls.

@pytest.fixture
def mock_httpx_get(monkeypatch):
    """Fixture to mock httpx.get for testing network-dependent functions."""
    
    # Mock response structure for fetch_last_half_hour
    mock_response_last_half_hour = {
        "data": [
            {
                "intensity": {
                    "actual": "150.5"
                }
            }
        ]
    }
    
    # Mock response structure for fetch_from_to
    mock_response_from_to = {
        "data": [
            {"intensity": {"actual": "100.0"}},
            {"intensity": {"actual": "120.0"}}
        ]
    }

    def mock_get(url, timeout):
        if "intensity" in url:
            return httpx.Response(
                json=mock_response_last_half_hour, 
                status_code=200
            )
        elif "/":
            # Simulate date range request success
            return httpx.Response(
                json=mock_response_from_to, 
                status_code=200
            )
        raise Exception("Unexpected URL called")

    monkeypatch.setattr(httpx, "get", mock_get)
    return mock_get

def test_fetch_last_half_hour_success(mock_httpx_get):
    """
    Tests fetch_last_half_hour when the API returns a successful response
    and extracts the 'actual' intensity value.
    """
    expected_intensity = "150.5"
    
    result = fetch_last_half_hour()
    assert result == expected_intensity

def test_fetch_last_half_hour_empty_data_error(mock_httpx_get):
    """
    Tests fetch_last_half_hour when the API returns an empty 'data' list,
    which should raise an IndexError when accessing [0].
    """
    # Configure mock to return empty data list
    def mock_get_empty_data(url, timeout):
        return httpx.Response(
            json={"data": []}, 
            status_code=200
        )

    with pytest.fixture(autouse=True):
        # Temporarily override the mock for this specific test
        monkeypatch.setattr(httpx, "get", mock_get_empty_data)

    with pytest.raises(IndexError):
        fetch_last_half_hour()

def test_fetch_from_to_success(mock_httpx_get):
    """
    Tests fetch_from_to when the API returns data for a specific date range.
    """
    start_date = "2023-01-01"
    end_date = "2023-01-05"
    
    expected_data = [
        {"intensity": {"actual": "100.0"}},
        {"intensity": {"actual": "120.0"}}
    ]
    
    result = fetch_from_to(start_date, end_date)
    assert result == expected_data

def test_fetch_from_to_empty_data(mock_httpx_get):
    """
    Tests fetch_from_to when the API returns an empty list for the date range.
    """
    # Configure mock to return empty data list
    def mock_get_empty_data(url, timeout):
        return httpx.Response(
            json={"data": []}, 
            status_code=200
        )

    with pytest.fixture(autouse=True):
        # Temporarily override the mock for this specific test
        monkeypatch.setattr(httpx, "get", mock_get_empty_data)

    result = fetch_from_to("2023-01-01", "2023-01-05")
    assert result == []

def test_fetch_from_to_http_error(monkeypatch):
    """
    Tests fetch_from_to when the underlying HTTP request fails (e.g., connection error).
    """
    # Mock httpx.get to raise an exception instead of

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import MagicMock
from datetime import date
import pytest
from unittest.mock import patch, MagicMock
from source_module import fetch_last_half_hour, fetch_from_to

# FIX: The previous test failed due to an issue with fixture handling or mocking setup.
# I will write a test to ensure fetch_last_half_hour handles a successful API response correctly.
@patch('source_module.httpx.get')
def test_fetch_last_half_hour_success(mock_get):
    """Tests fetch_last_half_hour when the API returns valid data."""
    # Setup mock response for a successful call
    mock_response = MagicMock()
    mock_response.status_code = 200
    
    # The structure expected by fetch_last_half_hour is:
    # response.json()["data"][0]["intensity"]["actual"]
    mock_response.json.return_value = {
        "data": [
            {
                "intensity": {
                    "actual": "150.5"
                }
            }
        ]
    }
    mock_get.return_value = mock_response

    # Execute the function
    result = fetch_last_half_hour()

    # Assertions based on the expected return type (str) and logic
    assert result == "150.5"
    mock_get.assert_called_once_with(
        "https://api.carbonintensity.org.uk/intensity", timeout=10
    )

# FIX: The previous test failed because it likely didn't correctly simulate an API error
# or empty data structure, leading to an unhandled exception (like KeyError or IndexError).
@patch('source_module.httpx.get')
def test_fetch_last_half_hour_empty_data_error(mock_get):
    """Tests fetch_last_half_hour when the API returns an empty 'data' list."""
    # Setup mock response where 'data' is an empty list
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "data": []
    }
    mock_get.return_value = mock_response

    # Expecting an IndexError because it tries to access [0] on an empty list
    with pytest.raises(IndexError):
        fetch_last_half_hour()

@patch('source_module.httpx.get')
def test_fetch_last_half_hour_http_error(mock_get):
    """Tests fetch_last_half_hour when httpx.get raises an exception (e.g., connection error)."""
    # Setup mock to raise an exception (simulating network failure)
    mock_get.side_effect = httpx.ConnectError("Connection failed")

    # Expecting the exception to propagate (or handle it if the function were wrapped, 
    # but based on source, it will raise the httpx exception)
    with pytest.raises(httpx.ConnectError):
        fetch_last_half_hour()

# FIX: The previous test likely failed because it didn't correctly simulate a successful
# response for fetch_from_to, or it didn't handle the structure correctly.
@patch('source_module.httpx.get')
def test_fetch_from_to_success(mock_get):
    """Tests fetch_from_to when the API returns a list of data for a date range."""
    start_date = "2023-01-01"
    end_date = "2023-01-31"
    expected_data = [
        {"intensity": {"actual": "100.0"}},
        {"intensity": {"actual": "110.0"}}
    ]

    # Setup mock response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"data": expected_data}
    mock_get.return_value = mock_response

    # Execute the function
    result = fetch_from_to(start_date, end_date)

    # Assertions based on the expected return type (list) and logic
    assert result == expected_data
    mock_get.assert_called_once_with(
        f"https://api.carbonintensity.org.uk/intensity/{start_date}/{end_date}", timeout=10
    )

# FIX: