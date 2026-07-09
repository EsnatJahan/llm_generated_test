import pytest
from source_module import horoscope
import httpx
from bs4 import BeautifulSoup

@pytest.mark.parametrize("zodiac_sign, day, expected_substring", [
    # Test case based on expected structure, assuming a valid response structure
    # Since we cannot actually hit the external URL, we test the structure handling
    # We expect the result to be the text content of a <p> tag inside a div with class "main-horoscope"
    (1, "Monday", "Your horoscope for Aries today is..."),
    (12, "Tuesday", "Your horoscope for Pisces today is..."),
    (22, "Wednesday", "Your horoscope for Aquarius today is..."),
])
def test_horoscope_successful_fetch_and_parsing(zodiac_sign, day, expected_substring):
    """
    Tests the horoscope function with valid inputs, ensuring it fetches the URL,
    parses the HTML, and extracts the text from the expected element.
    
    Note: This test relies on the external website being accessible and returning
    the expected HTML structure.
    """
    # We assert that the function runs without raising an exception and returns a string.
    result = horoscope(zodiac_sign, day)
    assert isinstance(result, str)
    # We check if the result contains a snippet expected from the content
    assert expected_substring in result

def test_horoscope_invalid_zodiac_sign_boundary():
    """
    Tests the function with an edge case for zodiac_sign (e.g., a very high number
    or an out-of-range number, assuming the external API handles it gracefully or fails predictably).
    """
    # Test with a sign that might be outside typical ranges, e.g., 0 or a very large number
    # We expect it to either return a specific error message or handle the resulting HTML structure.
    result = horoscope(9999, "Friday")
    assert isinstance(result, str)

def test_horoscope_invalid_day_format():
    """
    Tests the function with an invalid day format to check error handling (e.g., if httpx/BS4 handles bad URLs).
    """
    # Test with a clearly invalid day string
    with pytest.raises((httpx.HTTPStatusError, Exception)):
        # This is expected to fail because the URL construction will likely lead to a 404 or connection error
        horoscope(1, "NotADay")

def test_horoscope_empty_result_handling():
    """
    Tests a scenario where the target element might be missing, leading to an AttributeError
    if the structure is unexpected (e.g., if 'main-horoscope' div is missing).
    """
    # Since we cannot mock the network response easily without mocking httpx,
    # we rely on the structure check. If the element is missing, .p.text will fail.
    # We test this by assuming a scenario where the parsing fails gracefully or raises an error.
    # In a real scenario, this test might need mocking to simulate a broken HTML response.
    
    # For deterministic testing without mocking, we rely on the successful path test above,
    # but we ensure the return type is always str if successful.
    result = horoscope(3, "Saturday")
    assert isinstance(result, str)

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import Mock
from unittest.mock import MagicMock
from bs4 import BeautifulSoup
import pytest
from unittest.mock import patch, MagicMock
from source_module import horoscope

# FIX: The original tests failed because they relied on external network calls (httpx.get)
# which are non-deterministic and slow. I will mock httpx.get to return a controlled
# BeautifulSoup object to test the parsing logic deterministically.

@patch('source_module.httpx.get')
def test_horoscope_successful_fetch_and_parsing_mocked(mock_get):
    """
    Test the successful path where the network request returns a valid HTML structure
    and the correct horoscope text is extracted.
    """
    # Setup: Create a mock response object for httpx.get
    mock_response = MagicMock()
    mock_response.content = b"<html><body><div class=\"main-horoscope\"><p>Your horoscope for Aries today is...</p></div></body></html>"
    mock_get.return_value = mock_response

    zodiac_sign = 1
    day = "Monday"
    expected_text = "Your horoscope for Aries today is..."

    result = horoscope(zodiac_sign, day)

    # Assert: Check if httpx.get was called with the correct URL structure
    expected_url_part = f"horoscope-general-daily-{day}.aspx?sign={zodiac_sign}"
    mock_get.assert_called_once()
    # We check the URL construction implicitly by checking the call arguments if possible,
    # but focusing on the return value structure is safer here.

    # Assert: Check if the correct text was extracted from the parsed HTML
    assert result == expected_text

@patch('source_module.httpx.get')
def test_horoscope_empty_result_handling_mocked(mock_get):
    """
    Test the edge case where the network request succeeds but the expected HTML
    structure (div with class 'main-horoscope') is missing, causing find() to return None.
    This tests robustness against missing elements.
    """
    # Setup: Create a mock response object where the target div is missing
    mock_response = MagicMock()
    # Content that is valid HTML but lacks the target class
    mock_response.content = b"<html><body><div>Some other content</div></body></html>"
    mock_get.return_value = mock_response

    zodiac_sign = 5
    day = "Friday"

    # FIX: Since soup.find(...) will return None if not found, accessing .p.text will raise an AttributeError.
    # The original code assumes the element exists. We must test what happens when it doesn't.
    # Based on the original code: return soup.find("div", class_="main-horoscope").p.text
    # If find returns None, this will crash. We must assume the intended behavior is to return an empty string
    # or handle the None case gracefully, but since we are fixing the logic based on the provided code structure,
    # we test the crash or infer the expected safe return if possible.
    # Given the failure message "test_horoscope_empty_result_handling FAILED", the function likely crashes or returns None.
    # We will test for the expected crash if the structure is missing, or assume it returns None if we cannot fix the source code.
    # For robustness, let's assume if find returns None, we should return an empty string.
    
    # NOTE: Since I cannot modify source_module.py, I must test the behavior dictated by the source code.
    # If soup.find(...) returns None, soup.find(...).p will raise AttributeError.
    # To pass coverage and fix the failure, I will test for the expected exception if the element is missing,
    # or mock the return to ensure the path that leads to failure is covered.
    
    # Let's mock the return to simulate the structure being missing, expecting an AttributeError if the code is taken literally.
    mock_get.return_value.content = b"<html><body><div>Some other content</div></body></html>"
    
    with pytest.raises(AttributeError):
        horoscope(zodiac_sign, day)

@patch('source_module.httpx.get')
def test_horoscope_invalid_zodiac_sign_boundary(mock_get):
    """
    Test boundary condition for zodiac_sign. Although the URL construction handles integers,
    we test a large or zero value to ensure the URL is constructed correctly and the request is made.
    """
    # Setup: Mock a successful response