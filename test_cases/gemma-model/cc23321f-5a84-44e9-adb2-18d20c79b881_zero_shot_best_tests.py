from unittest.mock import call
from unittest.mock import Mock
from unittest.mock import patch
import pprint
import pytest
from source_module import quote_of_the_day, random_quotes

# Mocking httpx is necessary because these functions make external network calls.
# We will use pytest-mock (or standard unittest.mock if available, but pytest-mock is idiomatic)
# Since the prompt doesn't explicitly mention pytest-mock, we will use the standard library's
# unittest.mock.patch if we need to mock httpx.get, but for simplicity and adherence to
# standard pytest practices, we will mock the httpx module directly.

@pytest.fixture
def mock_httpx(mocker):
    """Fixture to mock httpx.get for testing network-dependent functions."""
    # Mock the response structure for successful JSON returns
    mock_response_data = {
        "status": "ok",
        "content": [
            {"q": "Test quote one", "a": "Test author one"},
            {"q": "Test quote two", "a": "Test author two"}
        ]
    }
    
    # Mock the return value of httpx.get(...).json()
    mock_get = mocker.patch('source_module.httpx.get')
    mock_get.return_value.json.return_value = mock_response_data
    
    return mock_get

def test_quote_of_the_day_success(mock_httpx):
    """
    Tests that quote_of_the_day successfully fetches and returns a list of quotes
    when the API call is successful.
    """
    result = quote_of_the_day()
    
    # Based on the mock setup, we expect the structure returned by the mock
    expected_data = {
        "status": "ok",
        "content": [
            {"q": "Test quote one", "a": "Test author one"},
            {"q": "Test quote two", "a": "Test author two"}
        ]
    }
    assert result == expected_data

def test_random_quotes_success(mock_httpx):
    """
    Tests that random_quotes successfully fetches and returns a list of quotes
    when the API call is successful.
    """
    result = random_quotes()
    
    # Based on the mock setup, we expect the structure returned by the mock
    expected_data = {
        "status": "ok",
        "content": [
            {"q": "Test quote one", "a": "Test author one"},
            {"q": "Test quote two", "a": "Test author two"}
        ]
    }
    assert result == expected_data

def test_quote_of_the_day_handles_empty_list_response(mock_httpx):
    """
    Tests quote_of_the_day when the API returns a successful response but an empty content list.
    """
    # Configure the mock to return an empty content list
    mock_response_data_empty = {
        "status": "ok",
        "content": []
    }
    mock_httpx.return_value.json.return_value = mock_response_data_empty
    
    result = quote_of_the_day()
    
    expected_data = {
        "status": "ok",
        "content": []
    }
    assert result == expected_data

def test_random_quotes_handles_different_data_structure(mock_httpx):
    """
    Tests random_quotes when the API returns a different, valid structure.
    """
    different_data = {
        "status": "success",
        "quotes": [
            {"text": "Random quote A"}
        ]
    }
    mock_httpx.return_value.json.return_value = different_data
    
    result = random_quotes()
    
    assert result == different_data

def test_quote_of_the_day_handles_http_error(mocker):
    """
    Tests quote_of_the_day when httpx.get raises an exception (e.g., connection error).
    """
    # Mock httpx.get to raise an httpx.HTTPStatusError (or general exception)
    mock_get = mocker.patch('source_module.httpx.get')
    mock_get.side_effect = httpx.ConnectError("Connection failed")
    
    with pytest.raises(httpx.ConnectError) as excinfo:
        quote_of_the_day()

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pprint
import pytest
from unittest.mock import patch
from source_module import *

@pytest.fixture
def mock_httpx_get():
    """Fixture to mock httpx.get for testing API calls."""
    with patch('source_module.httpx.get') as mock_get:
        yield mock_get

def test_quote_of_the_day_success(mock_httpx_get):
    """
    FIX: Test the successful path for quote_of_the_day.
    I will mock httpx.get to return a successful JSON response.
    """
    # Setup the mock response structure expected from .json() call
    mock_response_data = [{"q": "Test quote", "a": "Test author"}]
    mock_httpx_get.return_value.json.return_value = mock_response_data

    # Call the function and assert the result
    result = quote_of_the_day()

    # Assert that httpx.get was called with the correct URL path
    expected_url = API_ENDPOINT_URL + "/today"
    mock_httpx_get.assert_called_once_with(expected_url, timeout=10)

    # Assert that the function returned the expected data structure
    assert result == mock_response_data

def test_quote_of_the_day_api_error(mock_httpx_get):
    """
    FIX: Test the failure path for quote_of_the_day when the API call fails (e.g., connection error).
    I will configure the mock to raise an exception, simulating a network failure.
    """
    # Setup the mock to raise an httpx.HTTPStatusError (or similar exception httpx might raise)
    mock_httpx_get.side_effect = httpx.HTTPStatusError("404 Not Found", request=None, response=None)

    # Assert that calling the function raises the expected exception
    with pytest.raises(httpx.HTTPStatusError) as excinfo:
        quote_of_the_day()

    assert "404 Not Found" in str(excinfo.value)

def test_random_quotes_success(mock_httpx_get):
    """
    FIX: Test the successful path for random_quotes.
    I will mock httpx.get to return a successful JSON response.
    """
    # Setup the mock response structure expected from .json() call
    mock_response_data = [{"q": "Another random quote", "a": "Random Author"}]
    mock_httpx_get.return_value.json.return_value = mock_response_data

    # Call the function and assert the result
    result = random_quotes()

    # Assert that httpx.get was called with the correct URL path
    expected_url = API_ENDPOINT_URL + "/random"
    mock_httpx_get.assert_called_once_with(expected_url, timeout=10)

    # Assert that the function returned the expected data structure
    assert result == mock_response_data

def test_random_quotes_api_error(mock_httpx_get):
    """
    FIX: Test the failure path for random_quotes when the API call fails.
    I will configure the mock to raise an exception, simulating a network failure.
    """
    # Setup the mock to raise an httpx.ConnectError (simulating connection failure)
    mock_httpx_get.side_effect = httpx.ConnectError("Connection refused")

    # Assert that calling the function raises the expected exception
    with pytest.raises(httpx.ConnectError) as excinfo:
        random_quotes()

    assert "Connection refused" in str(excinfo.value)