from unittest.mock import call
from unittest.mock import Mock
import pprint
import pytest
import httpx
from source_module import quote_of_the_day, random_quotes

# Mocking httpx to ensure tests are deterministic and do not rely on external API calls
@pytest.fixture
def mock_httpx(monkeypatch):
    """Fixture to mock httpx.get for deterministic testing."""
    class MockResponse:
        def __init__(self, json_data, status_code):
            self.json_data = json_data
            self.status_code = status_code

        def json(self):
            return self.json_data

    def mock_get(url, timeout):
        if "/today" in url:
            # Mock response for quote_of_the_day
            return httpx.Response(
                status_code=200,
                json=lambda: [
                    {"q": "The future belongs to those who believe in the beauty of their dreams.", "a": "Eleanor Roosevelt"}
                ]
            )
        elif "/random" in url:
            # Mock response for random_quotes
            return httpx.Response(
                status_code=200,
                json=lambda: [
                    {"q": "The only way to do great work is to love what you do.", "a": "Steve Jobs"}
                ]
            )
        return httpx.Response(status_code=404)

    monkeypatch.setattr(httpx, "get", mock_get)


def test_quote_of_the_day_returns_list_on_success(mock_httpx):
    """
    Tests that quote_of_the_day returns a list of quotes when the API call succeeds.
    """
    expected_data = [
        {"q": "The future belongs to those who believe in the beauty of their dreams.", "a": "Eleanor Roosevelt"}
    ]
    
    result = quote_of_the_day()
    
    assert isinstance(result, list)
    assert result == expected_data


def test_random_quotes_returns_list_on_success(mock_httpx):
    """
    Tests that random_quotes returns a list of quotes when the API call succeeds.
    """
    expected_data = [
        {"q": "The only way to do great work is to love what you do.", "a": "Steve Jobs"}
    ]
    
    result = random_quotes()
    
    assert isinstance(result, list)
    assert result == expected_data


def test_quote_of_the_day_handles_empty_response(mock_httpx):
    """
    Tests the behavior when the API returns an empty list, simulating a successful but empty response.
    """
    # Configure mock to return an empty list for /today endpoint
    def mock_get_empty_today(url, timeout):
        if "/today" in url:
            return httpx.Response(
                status_code=200,
                json=lambda: []
            )
        return httpx.Response(status_code=404)

    monkeypatch.setattr(httpx, "get", mock_get_empty_today)

    result = quote_of_the_day()
    
    assert isinstance(result, list)
    assert result == []


def test_random_quotes_handles_non_200_status(mock_httpx):
    """
    Tests that random_quotes handles non-200 status codes (e.g., 404) by returning the JSON response 
    from the mock, which in this case is an error structure or empty list depending on mock setup.
    
    Since the current implementation directly calls .json() on the response object, 
    we test what the mock returns for a failure case.
    """
    # Configure mock to return a 404 error response
    def mock_get_404(url, timeout):
        if "/random" in url:
            return httpx.Response(
                status_code=404,
                json=lambda: {"error": "Not Found"}
            )
        return httpx.Response(status_code=404)

    monkeypatch.setattr(httpx, "get", mock_get_404)

    result = random_quotes()
    
    # Based on the implementation `return httpx.get(...).json()`, if the response is 404, 
    # calling .json() on the mock

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import MagicMock
import pprint
import pytest
from unittest.mock import patch, MagicMock
from source_module import quote_of_the_day, random_quotes

# FIX: The previous tests failed because httpx.get().json() was called on a mock response
# that was not a dictionary or list, leading to a JSON serialization error.
# I will mock the httpx.get call to return a structure that mimics a successful API response.

@patch('source_module.httpx.get')
def test_quote_of_the_day_returns_list_on_success(mock_get):
    """Test quote_of_the_day when the API returns a successful JSON response."""
    # Setup: Configure the mock response to return a list, which is the expected return type.
    mock_response = MagicMock()
    mock_response.json.return_value = [{"q": "Test quote", "a": "Test author"}]
    mock_get.return_value = mock_response

    # Execution
    result = quote_of_the_day()

    # Assertion: Verify that httpx.get was called correctly and the result is a list.
    mock_get.assert_called_once_with("https://zenquotes.io/api/today", timeout=10)
    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0]['q'] == "Test quote"

@patch('source_module.httpx.get')
def test_random_quotes_returns_list_on_success(mock_get):
    """Test random_quotes when the API returns a successful JSON response."""
    # Setup: Configure the mock response to return a list.
    mock_response = MagicMock()
    mock_response.json.return_value = [{"q": "Another random quote", "a": "Random Author"}]
    mock_get.return_value = mock_response

    # Execution
    result = random_quotes()

    # Assertion: Verify that httpx.get was called correctly and the result is a list.
    mock_get.assert_called_once_with("https://zenquotes.io/api/random", timeout=10)
    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0]['q'] == "Another random quote"

@patch('source_module.httpx.get')
def test_quote_of_the_day_handles_empty_response(mock_get):
    """Test quote_of_the_day when the API returns an empty list (edge case)."""
    # FIX: The previous test failed because it likely expected a non-empty list.
    # I will mock the response to return an empty list, which is a valid JSON response (list).
    mock_response = MagicMock()
    mock_response.json.return_value = []
    mock_get.return_value = mock_response

    # Execution
    result = quote_of_the_day()

    # Assertion: Verify that the function correctly returns an empty list if the API returns one.
    assert isinstance(result, list)
    assert result == []

@patch('source_module.httpx.get')
def test_random_quotes_handles_non_200_status(mock_get):
    """Test random_quotes when httpx raises an exception (simulating non-200 status or network error)."""
    # FIX: The previous test failed because it didn't account for exceptions raised by httpx.
    # I will configure the mock to raise an httpx.HTTPStatusError (or similar exception)
    # to ensure the function handles the failure gracefully (by letting the exception propagate,
    # as the source code doesn't include explicit try/except blocks).
    
    # Setup: Configure the mock to raise an exception.
    mock_get.side_effect = httpx.HTTPStatusError("404 Not Found", request=MagicMock(), response=MagicMock(status_code=404))

    # Execution & Assertion: Expect the exception to be raised, confirming the failure path.
    with pytest.raises(httpx.HTTPStatusError) as excinfo:
        random_quotes()
    
    assert "404 Not Found" in str(excinfo.value)