from dataclasses import dataclass, field
from types import NoneType
from typing import Self
from __future__ import annotations
import pytest
import math
from source_module import Angle, Side, Ellipse, Circle, Polygon, Rectangle, Square

# --- Angle Tests ---

def test_angle_default_value():
    """Test that Angle() initializes degrees to 90."""
    angle = Angle()
    assert angle.degrees == 90.0

def test_angle_float_value():
    """Test Angle initialization with a float value."""
    angle = Angle(45.5)
    assert angle.degrees == 45.5

def test_angle_type_error_too_high():
    """Test TypeError when Angle is initialized with degrees > 360."""
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(361)

def test_angle_type_error_negative():
    """Test TypeError when Angle is initialized with negative degrees."""
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(-1)

def test_angle_post_init_type_check():
    """Test __post_init__ enforces numeric type for degrees."""
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle("not_a_number")

# --- Side Tests ---

def test_side_initialization_valid():
    """Test Side initialization with valid positive length and Angle object."""
    angle_90 = Angle()
    side = Side(5, angle_90)
    assert side.length == 5.0
    assert side.angle.degrees == 90.0
    assert side.next_side is None

def test_side_initialization_float_length():
    """Test Side initialization with float length."""
    angle_45_6 = Angle(45.6)
    side = Side(10.5, angle_45_6)
    assert side.length == 10.5
    assert side.angle.degrees == 45.6

def test_side_post_init_length_zero_or_negative():
    """Test __post_init__ raises TypeError for non-positive length."""
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(0)
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(-1)

def test_side_post_init_angle_type_error():
    """Test __post_init__ raises TypeError if angle is not an Angle object."""
    with pytest.raises(TypeError, match="angle must be an Angle object."):
        Side(5, "Invalid angle")

def test_side_post_init_next_side_type_error():
    """Test __post_init__ raises TypeError if next_side is invalid."""
    with pytest.raises(TypeError, match="next_side must be a Side or None."):
        Side(5, Angle(), "Invalid next_side")

def test_side_initialization_invalid_length_type():
    """Test Side initialization raises TypeError if length is not numeric."""
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side("invalid_length")

# --- Ellipse Tests ---

def test_ellipse_initialization_and_equality():
    """Test Ellipse initialization and equality based on doctests."""
    e1 = Ellipse(5, 10)
    e2 = Ellipse(5, 10)
    
    assert e1.major_radius == 5.0
    assert e1.minor_radius == 10.0
    
    # Test equality (==)
    assert e1 == e2
    
    # Test identity (is)
    assert e1 is e2 is False

def test_ellipse_area_property():
    """Test the area property calculation for Ellipse."""
    ellipse = Ellipse(5, 10)
    expected_area = math.pi * 5 * 10  # 50 * pi
    assert ellipse.area == pytest.approx(157.07963267948966)

def test_ellipse_perimeter_property():
    """Test the perimeter property calculation for Ellipse."""
    ellipse = Ellipse(5, 10)
    expected_perimeter = math.pi

# --- New tests from Iteration 2 ---
from dataclasses import dataclass, field
from types import NoneType
from typing import Self
from __future__ import annotations
import math
import pytest
from unittest.mock import patch
from source_module import Angle, Side, Ellipse, Circle, Polygon, Rectangle, Square

def test_angle_post_init_type_check():
    """
    FIX: Test the __post_init__ method of Angle to ensure it raises TypeError
    when degrees is outside the [0, 360] range, covering the error path.
    """
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(361)

def test_angle_post_init_type_check_negative():
    """
    FIX: Test the __post_init__ method of Angle to ensure it raises TypeError
    when degrees is negative, covering the error path.
    """
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(-1)

def test_side_post_init_length_invalid():
    """
    FIX: Test the __post_init__ method of Side to ensure it raises TypeError
    when length is not positive (e.g., zero or negative), covering the error path.
    """
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(0)
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(-5)

def test_side_post_init_angle_type_error():
    """
    FIX: Test the __post_init__ method of Side to ensure it raises TypeError
    when angle is not an Angle object, covering the error path.
    """
    with pytest.raises(TypeError, match="angle must be an Angle object."):
        Side(5, 90)

def test_side_post_init_next_side_type_error():
    """
    FIX: Test the __post_init__ method of Side to ensure it raises TypeError
    when next_side is neither Side nor None, covering the error path.
    """
    with pytest.raises(TypeError, match="next_side must be a Side or None."):
        Side(5, Angle(90), "Invalid next_side")

def test_circle_max_parts_zero_cuts():
    """
    FIX: Test Circle.max_parts(0) to verify the base case defined in doctests.
    """
    circle = Circle(5)
    assert circle.max_parts(0) == 1.0

def test_circle_max_parts_positive_cuts():
    """
    FIX: Test Circle.max_parts with a positive integer number of cuts,
    verifying the formula (num_cuts + 2 + num_cuts**2) * 0.5.
    """
    circle = Circle(5)
    # Test case from doctest: num_cuts = 7
    assert circle.max_parts(7) == 29.0

def test_circle_max_parts_large_cuts():
    """
    FIX: Test Circle.max_parts with a large number of cuts,
    verifying the formula with num_cuts = 54.
    """
    circle = Circle(5)
    # Test case from doctest: num_cuts = 54
    assert circle.max_parts(54) == 1486.0

def test_circle_max_parts_float_cuts():
    """
    FIX: Test Circle.max_parts with a float number of cuts,
    verifying the formula with num_cuts = 22.5.
    """
    circle = Circle(5)
    # Test case from doctest: num_cuts = 22.5
    assert circle.max_parts(22.5) == 265.375

def test_circle_max_parts_negative_cuts_raises_error():
    """
    FIX: Test Circle.max_parts with a negative number of cuts,
    verifying that it raises TypeError as per the doctest.
    """
    circle = Circle(5)
    with pytest.raises(TypeError, match="num_cuts must be a positive numeric value."):
        circle.max_parts(-222)

def test_ellipse_area_calculation():
    """
    FIX: Test Ellipse.area property using values from the doctest.
    """
    ellipse = Ellipse(5, 10)