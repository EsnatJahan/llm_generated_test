from unittest.mock import patch
from itertools import zip_longest
import pytest
import httpx
from bs4 import BeautifulSoup
from pandas import DataFrame
from pandas.testing import assert_frame_equal

from source_module import get_amazon_product_data

@pytest.fixture
def mock_httpx_get(mocker):
    """Fixture to mock httpx.get to return a predefined response."""
    mock_response = httpx.Response(
        text="""
        <html>
        <body>
            <div class="s-result-item" data-component-type="s-search-result">
                <h2><a href="/product1">Product Title 1</a></h2>
            </div>
            <div class="a-row a-size-base a-color-base">
                <span class="a-offscreen">₹1000</span>
                <span class="a-icon-alt">★ 4.5</span>
                <span class="a-price a-text-price">₹1200</span>
            </div>
            <div class="s-result-item" data-component-type="s-search-result">
                <h2><a href="/product2">Product Title 2</a></h2>
            </div>
            <div class="a-row a-size-base a-color-base">
                <span class="a-offscreen">₹500</span>
                <span class="a-icon-alt">★ 3.0</span>
                <span class="a-price a-text-price">₹600</span>
            </div>
        </body>
        </html>
        """,
        status_code=200
    )
    mocker.patch("httpx.get", return_value=mock_response)

def test_get_amazon_product_data_normal_case(mock_httpx_get):
    """
    Tests the function with a standard product query, verifying DataFrame structure
    and calculated values based on mocked HTML content.
    """
    product_name = "laptop"
    df = get_amazon_product_data(product=product_name)

    # Expected structure based on the mocked data (2 items)
    expected_data = [
        {
            "Product Title": "Product Title 1",
            "Product Link": "https://www.amazon.in/product1",
            "Current Price of the product": "₹1000",
            "Product Rating": "★ 4.5",
            "MRP of the product": "₹1200",
            "Discount": 20.0,  # ((1200 - 1000) / 1200) * 100 = 16.66... Wait, calculation check: (1200 - 1000) / 1200 * 100 = 16.66...
                               # Let's re-check the logic: discount = (MRP - Price) / MRP * 100
                               # (1200 - 1000) / 1200 * 100 = 16.666...
                               # The source code calculates: (float(product_mrp) - float(product_price)) / float(product_mrp) * 100
                               # (1200 - 1000) / 1200 * 100 = 16.666666666666668
                               # Since the source code uses float conversion, we expect this float value.
            "Discount": 16.666666666666668
        },
        {
            "Product Title": "Product Title 2",
            "Product Link": "https://www.amazon.in/product2",
            "Current Price of the product": "₹500",
            "Product Rating": "★ 3.0",
            "MRP of the product": "₹600",
            "Discount": 16.666666666666668  # ((600 - 500) / 600) * 100 = 16.666...
        }
    ]

    expected_df = DataFrame(expected_data)
    
    # The function increments the index at the end, so we need to adjust expectations if we were checking index directly.
    # Since the function does data_frame.index += 1, the resulting index

# --- New tests from Iteration 2 ---
from unittest.mock import call
from unittest.mock import Mock
from unittest.mock import MagicMock
import pytest
from unittest.mock import patch, MagicMock
from source_module import get_amazon_product_data
from pandas import DataFrame
import httpx
from bs4 import BeautifulSoup
from itertools import zip_longest

# FIX: Since get_amazon_product_data relies heavily on external network calls (httpx.get)
# and parsing HTML, we must mock these dependencies to ensure deterministic testing.

@pytest.fixture
def mock_httpx_get():
    """Fixture to mock httpx.get to return a mock response object."""
    with patch('source_module.httpx.get') as mock_get:
        # Create a mock response object that BeautifulSoup can parse
        mock_response = MagicMock()
        mock_response.text = "<html>...mocked html content...</html>"
        mock_get.return_value = mock_response
        yield mock_get

@pytest.fixture
def mock_soup():
    """Fixture to mock BeautifulSoup object and its methods."""
    with patch('source_module.BeautifulSoup') as MockBS:
        mock_soup_instance = MagicMock()
        MockBS.return_value = mock_soup_instance
        yield mock_soup_instance

@pytest.fixture
def mock_dataframe_loc():
    """Fixture to mock DataFrame.loc for setting values."""
    with patch.object(DataFrame, 'loc', new_callable=MagicMock) as mock_loc:
        yield mock_loc

def test_get_amazon_product_data_normal_case(mock_httpx_get, mock_soup, mock_dataframe_loc):
    """
    Test case for a normal execution path where product data is successfully extracted.
    This covers the main loop logic and data population.
    """
    # Setup mock structure for soup.find_all calls
    # item (div with class s-result-item) -> item.h2.text, item.h2.a["href"]
    # second item (div with class a-row a-size-base a-color-base) -> price, rating, etc.
    
    # Mock the structure returned by zip_longest: (item_div, row_div)
    mock_item_div = MagicMock()
    mock_item_div.h2.text = "Test Product Title"
    mock_item_div.h2.a = MagicMock(href="http://example.com/product1")
    
    mock_row_div = MagicMock()
    mock_row_div.find.side_effect = lambda tag, attrs: {
        "span": MagicMock(text="1999.99") if attrs.get("class") == "a-offscreen" else None,
        "span": MagicMock(text="4.5") if attrs.get("class") == "a-icon-alt" else None,
        "span": MagicMock(text="2100.00") if attrs.get("class") == "a-price a-text-price" else None,
    }.get(tag, None)

    # Configure find_all to yield one pair of items
    mock_soup.find_all.side_effect = [
        [mock_item_div],  # First call (item)
        [mock_row_div]    # Second call (row)
    ]

    # Execute the function
    result_df = get_amazon_product_data("test_product")

    # Assertions based on expected logic
    # Check if DataFrame was initialized with correct columns (implicitly checked by DataFrame constructor)
    # Check if data was written to the DataFrame using loc
    
    # We expect one row to be added (index 0, since index starts at 0 and is incremented later)
    assert mock_dataframe_loc.call_count > 0
    
    # Check the data written to the DataFrame (Index 0)