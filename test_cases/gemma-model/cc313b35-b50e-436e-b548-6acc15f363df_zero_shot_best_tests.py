import pytest
from math import isclose

from source_module import focal_length_of_lens, object_distance, image_distance

def test_focal_length_of_lens_positive_inputs():
    """Test focal_length_of_lens with positive inputs matching doctest."""
    # Test case from doctest: focal_length_of_lens(10, 4) == 6.666666666666667
    expected = 6.666666666666667
    result = focal_length_of_lens(10, 4)
    assert isclose(result, expected)

def test_focal_length_of_lens_negative_result():
    """Test focal_length_of_lens with inputs resulting in a negative focal length."""
    # Test case from doctest: focal_length_of_lens(2.7, 5.8) == -5.0516129032258075
    expected = -5.0516129032258075
    result = focal_length_of_lens(2.7, 5.8)
    assert isclose(result, expected)

def test_focal_length_of_lens_zero_object_distance():
    """Test focal_length_of_lens raises ValueError when object_distance_from_lens is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        focal_length_of_lens(0, 20)

def test_focal_length_of_lens_zero_image_distance():
    """Test focal_length_of_lens raises ValueError when image_distance_from_lens is zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        focal_length_of_lens(10, 0)

def test_focal_length_of_lens_both_zero():
    """Test focal_length_of_lens raises ValueError when both inputs are zero."""
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        focal_length_of_lens(0, 0)

def test_object_distance_positive_result():
    """Test object_distance with inputs matching doctest."""
    # Test case from doctest: object_distance(10, 40) == -13.333333333333332
    expected = -13.333333333333332
    result = object_distance(10, 40)
    assert isclose(result, expected)

def test_object_distance_positive_result_2():
    """Test object_distance with inputs matching doctest."""
    # Test case from doctest: object_distance(6.2, 1.5) == 1.9787234042553192
    expected = 1.9787234042553192
    result = object_distance(6.2, 1.5)
    assert isclose(result, expected)

def test_object_distance_zero_image_distance():
    """Test object_distance raises ValueError when image_distance_from_lens is zero."""
    # Requires focal_length_of_lens to be non-zero for this test to proceed past the first check
    f = 10.0
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        object_distance(f, 0)

def test_object_distance_zero_focal_length():
    """Test object_distance raises ValueError when focal_length_of_lens is zero."""
    # Requires image_distance_from_lens to be non-zero for this test to proceed past the first check
    v = 20.0
    with pytest.raises(ValueError, match="Invalid inputs. Enter non zero values with respect to the sign convention."):
        object_distance(0, v)

def test_image_distance_positive_result():
    """Test image_distance with inputs matching doctest."""
    # Test case from doctest: image_