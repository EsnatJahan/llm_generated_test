import pytest
from source_module import rgb_to_cmyk

def test_rgb_to_cmyk_white():
    """Test case for converting white (255, 255, 255) to CMYK."""
    expected = (0, 0, 0, 0)
    result = rgb_to_cmyk(255, 255, 255)
    assert result == expected

def test_rgb_to_cmyk_gray():
    """Test case for converting a medium gray (128, 128, 128) to CMYK."""
    expected = (0, 0, 0, 50)
    result = rgb_to_cmyk(128, 128, 128)
    assert result == expected

def test_rgb_to_cmyk_black():
    """Test case for converting black (0, 0, 0) to CMYK."""
    expected = (0, 0, 0, 100)
    result = rgb_to_cmyk(0, 0, 0)
    assert result == expected

def test_rgb_to_cmyk_red():
    """Test case for converting pure red (255, 0, 0) to CMYK."""
    expected = (0, 100, 100, 0)
    result = rgb_to_cmyk(255, 0, 0)
    assert result == expected

def test_rgb_to_cmyk_green():
    """Test case for converting pure green (0, 255, 0) to CMYK."""
    expected = (100, 0, 100, 0)
    result = rgb_to_cmyk(0, 255, 0)
    assert result == expected

def test_rgb_to_cmyk_blue():
    """Test case for converting pure blue (0, 0, 255) to CMYK."""
    expected = (100, 100, 0, 0)
    result = rgb_to_cmyk(0, 0, 255)
    assert result == expected

def test_rgb_to_cmyk_boundary_min_values():
    """Test case for minimum valid input values (0, 0, 0)."""
    expected = (0, 0, 0, 100)
    result = rgb_to_cmyk(0, 0, 0)
    assert result == expected

def test_rgb_to_cmyk_boundary_max_values():
    """Test case for maximum valid input values (255, 255, 255)."""
    expected = (0, 0, 0, 0)
    result = rgb_to_cmyk(255, 255, 255)
    assert result == expected

def test_rgb_to_cmyk_mid_range_values():
    """Test case for a mid-range color (100, 150, 200) to check calculation logic."""
    # r=100/255 approx 0.392, g=150/255 approx 0.588, b=200/255 approx 0.784
    # max(r, g, b) = 0.784 (b)
    # k = 1 - 0.784 = 0.216
    # c = round(100 * (1 - 0.392 - 0.216) / (1 - 0.216)) = round(100 * 0.392 / 0.784) = round(50) = 50
    # m = round(100 * (1 - 0.588 - 0.216) / (1 - 0.216)) = round(100 * 0.296 / 0.784) = round(38) = 38
    # y = round(100 * (1 - 0.784 - 0.216) / (

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import rgb_to_cmyk

def test_rgb_to_cmyk_white():
    """Test case for white (255, 255, 255) which should result in (0, 0, 0, 0)."""
    # FIX: This test is kept to ensure the documented behavior is covered, although it might be covered already.
    assert rgb_to_cmyk(255, 255, 255) == (0, 0, 0, 0)

def test_rgb_to_cmyk_gray():
    """Test case for gray (128, 128, 128) which should result in (0, 0, 0, 50)."""
    # FIX: This test is kept to ensure the documented behavior is covered.
    assert rgb_to_cmyk(128, 128, 128) == (0, 0, 0, 50)

def test_rgb_to_cmyk_black():
    """Test case for black (0, 0, 0) which should result in (0, 0, 0, 100)."""
    # FIX: This test is kept to ensure the documented behavior is covered.
    assert rgb_to_cmyk(0, 0, 0) == (0, 0, 0, 100)

def test_rgb_to_cmyk_red():
    """Test case for red (255, 0, 0) which should result in (0, 100, 100, 0)."""
    # FIX: This test is kept to ensure the documented behavior is covered.
    assert rgb_to_cmyk(255, 0, 0) == (0, 100, 100, 0)

def test_rgb_to_cmyk_green():
    """Test case for green (0, 255, 0) which should result in (100, 0, 100, 0)."""
    # FIX: This test is kept to ensure the documented behavior is covered.
    assert rgb_to_cmyk(0, 255, 0) == (100, 0, 100, 0)

def test_rgb_to_cmyk_blue():
    """Test case for blue (0, 0, 255) which should result in (100, 100, 0, 0)."""
    # FIX: This test is kept to ensure the documented behavior is covered.
    assert rgb_to_cmyk(0, 0, 255) == (100, 100, 0, 0)

def test_rgb_to_cmyk_input_type_validation_raises_value_error():
    """Test case to ensure ValueError is raised when inputs are not integers (testing the first conditional branch)."""
    # FIX: This test covers the initial type checking block (line 31).
    with pytest.raises(ValueError) as excinfo:
        rgb_to_cmyk(255, 255, "a")
    assert "Expected int, found <class 'int'>, <class 'int'>, <class 'str'>" in str(excinfo.value)

    with pytest.raises(ValueError) as excinfo:
        rgb_to_cmyk(255, "255", 255)
    assert "Expected int, found <class 'int'>, <class 'str'>, <class 'int'>" in str(excinfo.value)

def test_rgb_to_cmyk_input_range_validation_raises_value_error():
    """Test case to ensure ValueError is raised when inputs are out of the 0..255 range (testing the second conditional branch)."""
    # FIX: This test covers the range checking block (line 35).
    with pytest.raises(ValueError) as excinfo:
        rgb_to_cmyk(256, 100, 100)
    assert "Expected int of the range 0..255" in str(excinfo.value)