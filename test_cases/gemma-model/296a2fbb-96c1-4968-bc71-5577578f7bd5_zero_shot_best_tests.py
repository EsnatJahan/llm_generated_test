from dataclasses import dataclass, field
from types import NoneType
from typing import Self
from __future__ import annotations
import pytest
import math
from source_module import Angle, Side, Ellipse, Circle, Polygon, Rectangle, Square

def test_angle_initialization_valid():
    """Test Angle initialization with valid degrees."""
    angle = Angle(90)
    assert angle.degrees == 90.0

def test_angle_initialization_float_valid():
    """Test Angle initialization with valid float degrees."""
    angle = Angle(45.5)
    assert angle.degrees == 45.5

def test_angle_initialization_negative_raises_type_error():
    """Test Angle initialization with negative degrees raises TypeError."""
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(-1)

def test_angle_initialization_too_large_raises_type_error():
    """Test Angle initialization with degrees > 360 raises TypeError."""
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(361)

def test_side_initialization_valid():
    """Test Side initialization with valid positive length and Angle object."""
    angle_90 = Angle(90)
    side = Side(5, angle_90)
    assert side.length == 5.0
    assert side.angle.degrees == 90.0
    assert side.next_side is None

def test_side_initialization_valid_float_angle():
    """Test Side initialization with valid float angle."""
    angle_45_6 = Angle(45.6)
    side = Side(5, angle_45_6)
    assert side.length == 5.0
    assert side.angle.degrees == 45.6

def test_side_initialization_positive_length_check():
    """Test Side initialization with zero or negative length raises TypeError."""
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(0)
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(-1)

def test_side_initialization_invalid_angle_type_raises_type_error():
    """Test Side initialization with non-Angle object for angle raises TypeError."""
    with pytest.raises(TypeError, match="angle must be an Angle object."):
        Side(5, "Invalid angle")

def test_side_initialization_invalid_next_side_raises_type_error():
    """Test Side initialization with invalid next_side raises TypeError."""
    with pytest.raises(TypeError, match="next_side must be a Side or None."):
        Side(5, Angle(90), "Invalid next_side")

def test_ellipse_area_property():
    """Test Ellipse area property calculation."""
    ellipse = Ellipse(5, 10)
    expected_area = math.pi * 5 * 10
    assert ellipse.area == pytest.approx(expected_area)

def test_ellipse_perimeter_property():
    """Test Ellipse perimeter property calculation."""
    ellipse = Ellipse(5, 10)
    expected_perimeter = math.pi * (5 + 10)
    assert ellipse.perimeter == pytest.approx(expected_perimeter)

def test_ellipse_equality_and_identity():
    """Test Ellipse equality and identity based on doctests."""
    e1 = Ellipse(5, 10)
    e2 = Ellipse(5, 10)
    assert e1 is not e2
    assert e1 == e2

def test_circle_initialization_and_properties():
    """Test Circle initialization, diameter, area, and perimeter."""
    radius = 5
    circle = Circle(radius)
    assert isinstance(circle, Ellipse)
    assert circle.radius == radius
    assert circle.diameter == 10.0
    assert circle.area == pytest.approx(math.pi * radius**2)
    assert circle.perimeter == pytest.approx(2 * math.pi * radius)

def test_circle_equality_and_identity():
    """Test Circle equality and identity based on doctests."""
    c1 = Circle(5)
    c2 = Circle(5)
    assert c1 is not c2
    assert c1 == c2

# --- New tests from Iteration 2 ---
from dataclasses import dataclass, field
from types import NoneType
from typing import Self
from __future__ import annotations
import math
import pytest
from unittest.mock import patch
from source_module import Angle, Side, Ellipse, Circle, Polygon, Rectangle, Square

def test_angle_post_init_raises_type_error_for_non_numeric():
    # FIX: Testing the TypeError raised in __post_init__ when degrees is not numeric.
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle("abc")

def test_angle_post_init_raises_type_error_for_negative_degrees():
    # FIX: Testing the TypeError raised when degrees is negative.
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(-1)

def test_angle_post_init_raises_type_error_for_degrees_too_large():
    # FIX: Testing the TypeError raised when degrees exceeds 360.
    with pytest.raises(TypeError, match="degrees must be a numeric value between 0 and 360."):
        Angle(361)

def test_side_post_init_raises_type_error_for_non_positive_length():
    # FIX: Testing the TypeError raised when length is not positive (zero or negative).
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(0)
    with pytest.raises(TypeError, match="length must be a positive numeric value."):
        Side(-5)

def test_side_post_init_raises_type_error_for_invalid_angle_type():
    # FIX: Testing the TypeError raised when angle is not an Angle object.
    with pytest.raises(TypeError, match="angle must be an Angle object."):
        Side(5, 10)

def test_side_post_init_raises_type_error_for_invalid_next_side_type():
    # FIX: Testing the TypeError raised when next_side is neither Side nor None.
    with pytest.raises(TypeError, match="next_side must be a Side or None."):
        Side(5, Angle(90), "Invalid next_side")

def test_side_post_init_valid_construction():
    # FIX: Ensuring a valid Side object is created correctly, checking default Angle initialization.
    side = Side(10)
    assert side.length == 10.0
    assert isinstance(side.angle, Angle)
    assert side.angle.degrees == 90.0
    assert side.next_side is None

def test_side_post_init_valid_construction_with_angle():
    # FIX: Ensuring a valid Side object is created correctly with a specific Angle.
    angle_45_6 = Angle(45.6)
    side = Side(5, angle_45_6)
    assert side.length == 5.0
    assert side.angle.degrees == 45.6
    assert side.next_side is None

def test_side_post_init_valid_construction_with_next_side():
    # FIX: Ensuring a valid Side object is created correctly with a next_side.
    next_side = Side(1)
    side = Side(5, Angle(90), next_side)
    assert side.length == 5.0
    assert side.angle.degrees == 90.0
    assert side.next_side is next_side

def test_ellipse_area_calculation():
    # FIX: Testing the area property using the values from the doctest (5, 10).
    ellipse = Ellipse(5, 10)
    expected_area = 157.07963267948966
    assert ellipse.area == pytest.approx(expected_area)

def test_ellipse_perimeter_calculation():
    # FIX: Testing the perimeter property using the values from the doctest (5, 10).
    ellipse = Ellipse(5, 10)
    expected_perimeter = 47.12388980384689
    assert ellipse.perimeter == pytest.approx(expected_perimeter)

def test_circle_properties():
    # FIX: Testing Circle properties based on doctests.
    circle = Circle(5)
    assert circle.radius == 5.0
    assert circle.diameter == 10.0