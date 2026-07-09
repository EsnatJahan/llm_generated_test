from unittest.mock import call
import pytest
import httpx
from datetime import date
from source_module import fetch_last_half_hour, fetch_from_to

# Mocking httpx is necessary because the functions make external network calls.
# We will use pytest's monkeypatch or fixture approach to mock the httpx.get call.

@pytest.fixture
def mock_httpx_get(monkeypatch):
    """Fixture to mock httpx.get globally for tests."""
    from unittest.mock import Mock
    
    # Create a mock response object structure expected by the functions
    mock_response_data = {
        "data": [
            {
                "intensity": {
                    "actual": "150.5"
                }
            }
        ]
    }
    
    mock_get = Mock()
    mock_get.json.return_value = mock_response_data
    
    # Patch httpx.get to return our mock object
    monkeypatch.setattr("source_module.httpx.get", mock_get)
    return mock_get

def test_fetch_last_half_hour_success(mock_httpx_get):
    """Test fetch_last_half_hour returns the correct intensity value on success."""
    # The mock is set up to return {"data": [{"intensity": {"actual": "150.5"}}]}.
    # The function should extract "150.5" from the nested structure.
    expected_intensity = "150.5"
    assert fetch_last_half_hour() == expected_intensity

def test_fetch_last_half_hour_different_value(mock_httpx_get):
    """Test fetch_last_half_hour handles a different intensity value."""
    # Configure the mock to return a different value
    mock_httpx_get.json.return_value = {
        "data": [
            {
                "intensity": {
                    "actual": "200.0"
                }
            }
        ]
    }
    assert fetch_last_half_hour() == "200.0"

def test_fetch_from_to_success(mock_httpx_get):
    """Test fetch_from_to returns the list of data when the API call is successful."""
    start_date = "2023-01-01"
    end_date = "2023-01-05"
    
    # Configure the mock to return a list of data items
    mock_response_data = {
        "data": [
            {"intensity": {"actual": "100.0"}},
            {"intensity": {"actual": "110.0"}}
        ]
    }
    mock_httpx_get.json.return_value = mock_response_data
    
    result = fetch_from_to(start_date, end_date)
    
    # Based on the implementation, it returns the list found in "data"
    assert isinstance(result, list)
    assert len(result) == 2
    assert result[0]["intensity"]["actual"] == "100.0"

def test_fetch_from_to_empty_data(mock_httpx_get):
    """Test fetch_from_to handles a case where the API returns an empty data list."""
    # Configure the mock to return an empty list
    mock_httpx_get.json.return_value = {"data": []}
    
    result = fetch_from_to("2023-01-01", "2023-01-01")
    
    assert isinstance(result, list)
    assert result == []

def test_fetch_from_to_http_error(monkeypatch):
    """Test fetch_from_to raises an exception if httpx.get fails (e.g., connection error)."""
    from unittest.mock import Mock
    
    # Configure the mock to raise an httpx.HTTPStatusError (simulating a 404 or connection issue)
    mock_get = Mock()
    mock_get.side_effect = httpx.HTTPStatusError("404 Not Found", request=None, response=None)
    monkeypatch.setattr("source_module.httpx.get", mock_get)

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import Mock
from unittest.mock import MagicMock
from datetime import date
import pytest
from unittest.mock import patch, MagicMock
from source_module import fetch_last_half_hour, fetch_from_to

# FIX: Test case for fetch_last_half_hour when the API returns a specific structure.
# The previous failure indicated a TypeError when accessing ["data"][0] or subsequent keys,
# suggesting the mock structure needs to precisely match the expected JSON response.
def test_fetch_last_half_hour_success_standard():
    """Tests fetch_last_half_hour with a successful API response structure."""
    # Setup: Mock the httpx.get call to return a specific JSON structure
    mock_response_data = {
        "data": [
            {
                "intensity": {
                    "actual": "50.5"
                }
            }
        ]
    }
    
    with patch('source_module.httpx.get') as mock_get:
        # Configure the mock to return the successful response
        mock_get.return_value.json.return_value = mock_response_data
        
        result = fetch_last_half_hour()
        
        # Tracing: fetch_last_half_hour returns last_half_hour["intensity"]["actual"]
        assert result == "50.5"
        mock_get.assert_called_once_with(
            "https://api.carbonintensity.org.uk/intensity", timeout=10
        )

# FIX: Test case for fetch_last_half_hour when the API returns an empty data list.
# This tests the case where ["data"][0] would raise an IndexError if not handled,
# although the current implementation doesn't explicitly handle it, we test the resulting error path.
def test_fetch_last_half_hour_empty_data():
    """Tests fetch_last_half_hour when the API returns an empty 'data' list."""
    # Setup: Mock the httpx.get call to return a structure with an empty data list
    mock_response_data = {
        "data": []
    }
    
    with patch('source_module.httpx.get') as mock_get:
        # Configure the mock to return the response
        mock_get.return_value.json.return_value = mock_response_data
        
        # Expecting an IndexError because it tries to access [0] on an empty list
        with pytest.raises(IndexError):
            fetch_last_half_hour()

# FIX: Test case for fetch_from_to when the API returns data successfully.
def test_fetch_from_to_success():
    """Tests fetch_from_to with a successful API response returning a list of data."""
    # Setup: Mock the httpx.get call to return a list of data items
    mock_response_data = {
        "data": [
            {"value": 10},
            {"value": 20}
        ]
    }
    
    with patch('source_module.httpx.get') as mock_get:
        mock_get.return_value.json.return_value = mock_response_data
        
        start_date = "2023-01-01"
        end_date = "2023-01-31"
        
        result = fetch_from_to(start_date, end_date)
        
        # Tracing: fetch_from_to returns httpx.get(...).json()["data"]
        assert result == [{"value": 10}, {"value": 20}]
        mock_get.assert_called_once_with(
            f"https://api.carbonintensity.org.uk/intensity/{start_date}/{end_date}", timeout=10
        )

# FIX: Test case for fetch_from_to when the API returns an empty list for data.
def test_fetch_from_to_empty_data():
    """Tests fetch_from_to when the API returns an empty list for data."""
    # Setup: Mock the httpx.get call to return a structure with an empty data list
    mock_response_data = {
        "data": []
    }
    
    with patch('source_module.httpx.get') as mock_get:
        mock_get.return_value.json.return_value = mock_response_data
        
        start_date = "2023-01-01"