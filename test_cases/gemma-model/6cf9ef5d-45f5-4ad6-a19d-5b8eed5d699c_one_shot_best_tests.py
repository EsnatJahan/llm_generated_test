import pytest
from math import isclose
from source_module import focal_length, object_distance, image_distance

def test_focal_length_standard_case():
    """Tests focal_length with standard positive inputs based on doctests."""
    # isclose(focal_length(10, 20), 6.66666666666666)
    expected = 6.66666666666666
    assert isclose(focal_length(10, 20), expected)

def test_focal_length_precise_case():
    """Tests focal_length with precise float inputs based on doctests."""
    # isclose(focal_length(9.5, 6.7), 3.929012346)
    expected = 3.929012346
    assert isclose(focal_length(9.5, 6.7), expected)

def test_focal_length_zero_object_distance_raises_value_error():
    """Tests focal_length raises ValueError when distance_of_object is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        focal_length(0, 20)

def test_focal_length_zero_image_distance_raises_value_error():
    """Tests focal_length raises ValueError when distance_of_image is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        focal_length(10, 0)

def test_focal_length_negative_inputs():
    """Tests focal_length behavior with negative inputs (assuming they follow sign convention)."""
    # f = 1 / (1/u + 1/v)
    # Test case: u = -10, v = -20. f = 1 / (-1/10 - 1/20) = 1 / (-3/20) = -20/3 approx -6.666...
    expected = -6.66666666666666
    assert isclose(focal_length(-10, -20), expected)

def test_object_distance_standard_case():
    """Tests object_distance with inputs matching doctests."""
    # isclose(object_distance(30, 20), -60.0)
    expected = -60.0
    assert isclose(object_distance(30, 20), expected)

def test_object_distance_precise_case():
    """Tests object_distance with precise float inputs based on doctests."""
    # isclose(object_distance(10.5, 11.7), 102.375)
    expected = 102.375
    assert isclose(object_distance(10.5, 11.7), expected)

def test_object_distance_zero_image_distance_raises_value_error():
    """Tests object_distance raises ValueError when distance_of_image is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        object_distance(10, 0)

def test_object_distance_zero_focal_length_raises_value_error():
    """Tests object_distance raises ValueError when focal_length is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        object_distance(0, 10)

def test_image_distance_standard_case():
    """Tests image_distance with inputs matching doctests."""
    # isclose(image_distance(10, 40), 13.33333333)
    expected = 13.33333333
    assert isclose(image_distance(10, 40), expected)

def test_image_distance_precise_case():
    """Tests image_distance with precise float inputs based on doctests."""
    # isclose(image_distance(1.5, 6.7), 1.932692308)
    expected = 1.9326923