import pytest
from source_module import rgb_to_cmyk

def test_rgb_to_cmyk_white():
    """Test case for white color (255, 255, 255) which should result in (0, 0, 0, 0)."""
    result = rgb_to_cmyk(255, 255, 255)
    assert result == (0, 0, 0, 0)

def test_rgb_to_cmyk_gray():
    """Test case for a medium gray color (128, 128, 128) which should result in (0, 0, 0, 50)."""
    result = rgb_to_cmyk(128, 128, 128)
    assert result == (0, 0, 0, 50)

def test_rgb_to_cmyk_black():
    """Test case for black color (0, 0, 0) which should result in (0, 0, 0, 100)."""
    result = rgb_to_cmyk(0, 0, 0)
    assert result == (0, 0, 0, 100)

def test_rgb_to_cmyk_red():
    """Test case for pure red color (255, 0, 0) which should result in (0, 100, 100, 0)."""
    result = rgb_to_cmyk(255, 0, 0)
    assert result == (0, 100, 100, 0)

def test_rgb_to_cmyk_green():
    """Test case for pure green color (0, 255, 0) which should result in (100, 0, 100, 0)."""
    result = rgb_to_cmyk(0, 255, 0)
    assert result == (100, 0, 100, 0)

def test_rgb_to_cmyk_blue():
    """Test case for pure blue color (0, 0, 255) which should result in (100, 100, 0, 0)."""
    result = rgb_to_cmyk(0, 0, 255)
    assert result == (100, 100, 0, 0)

def test_rgb_to_cmyk_mid_range_color():
    """Test case for a mid-range color (e.g., 100, 150, 200) to check general calculation."""
    # Based on manual calculation or trusting the formula for a non-trivial case.
    # For (100, 150, 200):
    # r=100/255 approx 0.392157
    # g=150/255 approx 0.588235
    # b=200/255 approx 0.784314
    # max(r,g,b) = b (0.784314)
    # k = 1 - 0.784314 approx 0.215686
    # c = round(100 * (1 - 0.392157 - 0.215686) / (1 - 0.215686)) = round(100 * 0.392157 / 0.784314) = round(49.999) = 50
    # m = round(100 * (1 - 0.588235 - 0.215686) / (1 - 0.215686)) = round(100 * 0.296079 / 0.784314) = round(37.777) = 38
    # y = round(100 * (1 - 0.784314 - 0.215686) / (1 - 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import rgb_to_cmyk

def test_rgb_to_cmyk_input_type_validation():
    """
    FIX: Test the input validation branch where non-integer types are passed,
    which should raise a ValueError.
    """
    # Test case based on doctest: rgb_to_cmyk(255, 200, "a") raises ValueError
    with pytest.raises(ValueError) as excinfo:
        rgb_to_cmyk(255, 200, "a")
    assert "Expected int, found <class 'int'>, <class 'int'>, <class 'str'>" in str(excinfo.value)

    with pytest.raises(ValueError) as excinfo:
        rgb_to_cmyk(100, 200.5, 100)
    assert "Expected int, found <class 'int'>, <class 'float'>, <class 'int'>" in str(excinfo.value)

def test_rgb_to_cmyk_range_validation():
    """
    FIX: Test the input validation branch where inputs are outside the 0..255 range,
    which should raise a ValueError.
    """
    # Test case based on doctest: rgb_to_cmyk(255, 255, 999) raises ValueError
    with pytest.raises(ValueError) as excinfo:
        rgb_to_cmyk(255, 255, 999)
    assert "Expected int of the range 0..255" in str(excinfo.value)

    with pytest.raises(ValueError) as excinfo:
        rgb_to_cmyk(-1, 100, 100)
    assert "Expected int of the range 0..255" in str(excinfo.value)

def test_rgb_to_cmyk_white():
    """
    Test case for white (255, 255, 255) based on doctest: (0, 0, 0, 0).
    This covers the path where r=g=b=1, k=0, and the final return path.
    """
    # FIX: Explicitly test the white case to ensure coverage of the main logic path.
    expected = (0, 0, 0, 0)
    assert rgb_to_cmyk(255, 255, 255) == expected

def test_rgb_to_cmyk_gray():
    """
    Test case for gray (128, 128, 128) based on doctest: (0, 0, 0, 50).
    This covers the path where r=g=b=128/255, k = 1 - (128/255), and subsequent calculations.
    """
    # FIX: Explicitly test the gray case to ensure coverage of the main logic path.
    expected = (0, 0, 0, 50)
    assert rgb_to_cmyk(128, 128, 128) == expected

def test_rgb_to_cmyk_black():
    """
    Test case for black (0, 0, 0) based on doctest: (0, 0, 0, 100).
    This covers the specific branch where k == 1 (pure black).
    """
    # FIX: Explicitly test the black case to ensure coverage of the k == 1 branch.
    expected = (0, 0, 0, 100)
    assert rgb_to_cmyk(0, 0, 0) == expected

def test_rgb_to_cmyk_red():
    """
    Test case for red (255, 0, 0) based on doctest: (0, 100, 100, 0).
    This covers the path where r=1, g=0, b=0.
    """
    # FIX: Explicitly test the red case to ensure coverage of the main logic path.
    expected = (0, 100, 100, 0)