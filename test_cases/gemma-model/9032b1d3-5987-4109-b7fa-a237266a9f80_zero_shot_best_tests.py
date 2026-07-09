from unittest.mock import call
from unittest.mock import Mock
from unittest.mock import MagicMock
from bs4 import BeautifulSoup
import pytest
from unittest.mock import patch, MagicMock
from source_module import horoscope

# FIX: The original tests likely failed because they relied on live network calls,
# which are non-deterministic and slow. I will mock httpx.get to return a controlled
# response containing specific HTML structure to test the parsing logic accurately.

@patch('source_module.httpx.get')
def test_horoscope_successful_retrieval(mock_get):
    """
    Test case for a successful API call where the BeautifulSoup parsing should succeed.
    This tests the happy path of the function.
    """
    # Setup: Create a mock response object for httpx.get
    mock_response = MagicMock()
    mock_response.content = b"<html><body><div class=\"main-horoscope\"><p>Your horoscope for 1 on 1 is...</p></div></body></html>"
    mock_get.return_value = mock_response

    zodiac_sign = 1
    day = "1-1"
    expected_text = "Your horoscope for 1 on 1 is..."

    result = horoscope(zodiac_sign, day)

    # Assert: Check if httpx.get was called with the correct URL structure
    expected_url = (
        "https://www.horoscope.com/us/horoscopes/general/"
        f"horoscope-general-daily-{day}.aspx?sign={zodiac_sign}"
    )
    mock_get.assert_called_once_with(expected_url, timeout=10)

    # Assert: Check if the function returned the text extracted from the mock HTML
    assert result == expected_text

@patch('source_module.httpx.get')
def test_horoscope_handles_empty_content(mock_get):
    """
    Test case for when the network request succeeds but returns empty content,
    which should cause BeautifulSoup to fail finding the element.
    """
    # Setup: Mock a response with empty content
    mock_response = MagicMock()
    mock_response.content = b""
    mock_get.return_value = mock_response

    zodiac_sign = 5
    day = "10-10"

    # FIX: Since soup.find() will likely return None if content is empty,
    # accessing .p.text will raise an AttributeError. We must test for this expected failure
    # or ensure the function handles it gracefully (which it currently doesn't, leading to a crash).
    # Based on the original code, we expect an AttributeError if the element is not found.
    with pytest.raises(AttributeError):
        horoscope(zodiac_sign, day)

@patch('source_module.httpx.get')
def test_horoscope_handles_missing_main_horoscope_div(mock_get):
    """
    Test case for when the HTML structure is valid but the target element is missing.
    This tests the robustness when soup.find() returns None.
    """
    # Setup: Mock a response with valid HTML but missing the target div
    mock_response = MagicMock()
    mock_response.content = b"<html><body><div>some other div</div></body></html>"
    mock_get.return_value = mock_response

    zodiac_sign = 2
    day = "2-2"

    # FIX: The original code assumes soup.find(...) returns an element, then accesses .p.text.
    # If find returns None, this will raise an AttributeError. We test for this expected failure.
    with pytest.raises(AttributeError):
        horoscope(zodiac_sign, day)

@patch('source_module.httpx.get')
def test_horoscope_handles_different_sign_and_day_format(mock_get):
    """
    Test case to ensure the function correctly constructs the URL with different inputs
    and successfully parses the expected text from a mocked response.
    This covers the logic path for different inputs, ensuring URL construction is correct.
    """
    # Setup: Mock a response for a different sign/day combination
    mock_response = MagicMock()
    mock_response.content = b"<html><body><div class=\"main-horoscope\"><p>Your horoscope for 12 on 25 is...</p></div></body></html>"
    mock_get.return_value = mock_response

    zodiac_sign = 12
    day = "25-12"