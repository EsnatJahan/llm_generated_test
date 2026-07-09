import pytest
from math import isclose
from source_module import focal_length_of_lens, object_distance, image_distance

def test_focal_length_of_lens_positive_inputs():
    """Tests focal_length_of_lens with positive inputs based on doctests."""
    # Test case from doctest: f = 1 / (1/4 - 1/10) = 1 / (0.25 - 0.1) = 1 / 0.15 = 6.666...
    expected = 6.666666666666667
    result = focal_length_of_lens(10, 4)
    assert isclose(result, expected)

def test_focal_length_of_lens_negative_result():
    """Tests focal_length_of_lens resulting in a negative focal length based on doctests."""
    # Test case from doctest: f = 1 / (1/5.8 - 1/2.7) = 1 / (0.17241379 - 0.37037037) = 1 / (-0.19795658) approx -5.0516...
    expected = -5.0516129032258075
    result = focal_length_of_lens(2.7, 5.8)
    assert isclose(result, expected)

def test_focal_length_of_lens_zero_object_distance():
    """Tests focal_length_of_lens raises ValueError when object_distance_from_lens is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        focal_length_of_lens(0, 20)

def test_focal_length_of_lens_zero_image_distance():
    """Tests focal_length_of_lens raises ValueError when image_distance_from_lens is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        focal_length_of_lens(10, 0)

def test_object_distance_positive_result():
    """Tests object_distance with inputs resulting in a negative distance based on doctests."""
    # Test case from doctest: u = 1 / (1/40 - 1/10) = 1 / (0.025 - 0.1) = 1 / (-0.075) = -13.333...
    expected = -13.333333333333332
    result = object_distance(10, 40)
    assert isclose(result, expected)

def test_object_distance_positive_result_2():
    """Tests object_distance with inputs resulting in a positive distance based on doctests."""
    # Test case from doctest: u = 1 / (1/1.5 - 1/6.2) = 1 / (0.6666... - 0.16129...) = 1 / 0.5053... approx 1.9787...
    expected = 1.9787234042553192
    result = object_distance(6.2, 1.5)
    assert isclose(result, expected)

def test_object_distance_zero_image_distance():
    """Tests object_distance raises ValueError when image_distance_from_lens is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        object_distance(5, 0)

def test_object_distance_zero_focal_length():
    """Tests object_distance raises ValueError when focal_length_of_lens is zero."""
    # If f=0, 1/f is infinity, leading to division by zero in the formula structure.
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        object_distance(0, 20)

def test_image_distance_positive_result():
    """Tests image_distance with inputs resulting in a positive distance based on doctests."""
    # Test case from doctest