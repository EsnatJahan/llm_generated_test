import pytest
from math import isclose

from source_module import check_args, horizontal_distance, max_height, total_time

def test_check_args_valid_inputs():
    """Test check_args with valid positive float inputs."""
    check_args(10.0, 45.0)
    # Should pass without raising an exception

def test_check_args_valid_integer_inputs():
    """Test check_args with valid integer inputs."""
    check_args(50, 30)
    # Should pass without raising an exception

def test_check_args_invalid_velocity_type():
    """Test check_args raises TypeError for non-numeric velocity."""
    with pytest.raises(TypeError, match='Invalid velocity. Should be an integer or float.'):
        check_args("a", 45)

def test_check_args_invalid_angle_type():
    """Test check_args raises TypeError for non-numeric angle."""
    with pytest.raises(TypeError, match='Invalid angle. Should be an integer or float.'):
        check_args(10, [45])

def test_check_args_angle_too_large():
    """Test check_args raises ValueError when angle is greater than 90."""
    with pytest.raises(ValueError, match='Invalid angle. Range is 1-90 degrees.'):
        check_args(10, 90.1)

def test_check_args_angle_too_small():
    """Test check_args raises ValueError when angle is less than 1."""
    with pytest.raises(ValueError, match='Invalid angle. Range is 1-90 degrees.'):
        check_args(10, 0.99)

def test_check_args_negative_velocity():
    """Test check_args raises ValueError when velocity is negative."""
    with pytest.raises(ValueError, match='Invalid velocity. Should be a positive number.'):
        check_args(-10, 45)

def test_horizontal_distance_known_values():
    """Test horizontal_distance against known values from documentation."""
    # Test case 1: (30, 45) -> 91.77
    assert horizontal_distance(30, 45) == 91.77
    # Test case 2: (100, 78) -> 414.76
    assert horizontal_distance(100, 78) == 414.76

def test_horizontal_distance_edge_case_small_values():
    """Test horizontal_distance with small, valid inputs."""
    # Test case: v0=1, angle=45. Expected: round(1^2 * sin(90) / 9.80665, 2) = round(1/9.80665, 2) = 0.10
    expected = round(1**2 * sin(radians(90)) / g, 2)
    assert horizontal_distance(1, 90) == expected

def test_horizontal_distance_negative_velocity_raises_error():
    """Test horizontal_distance raises ValueError for negative velocity."""
    with pytest.raises(ValueError, match='Invalid velocity. Should be a positive number.'):
        horizontal_distance(-1, 20)

def test_horizontal_distance_invalid_angle_raises_error():
    """Test horizontal_distance raises ValueError for angle outside [1, 90]."""
    with pytest.raises(ValueError, match='Invalid angle. Range is 1-90 degrees.'):
        horizontal_distance(30, 0)
    with pytest.raises(ValueError, match='Invalid angle. Range is 1-90 degrees.'):
        horizontal_distance(30, 91)

def test_max_height_known_values():
    """Test max_height against known values from documentation."""
    # Test case 1: (30, 45) -> 22.94
    assert max_height(30, 45) == 22.94
    # Test case 2: (100, 78) -> 487.82
    assert max_height(100, 78) == 487.82

# --- New tests from Iteration 2 ---
from math import radians
from math import sin
import pytest
from unittest.mock import patch
from source_module import horizontal_distance, max_height, total_time, check_args

def test_horizontal_distance_known_values():
    """Test horizontal_distance with known values from documentation."""
    # FIX: Testing known values to ensure the core calculation matches the expected results.
    assert horizontal_distance(30, 45) == 91.77
    assert horizontal_distance(100, 78) == 414.76

def test_horizontal_distance_invalid_velocity_raises_value_error():
    """Test horizontal_distance raises ValueError for negative velocity, as per doctest."""
    # FIX: Explicitly test the branch where init_velocity < 0, which should trigger ValueError via check_args.
    with pytest.raises(ValueError, match='Invalid velocity. Should be a positive number.'):
        horizontal_distance(-1, 20)

def test_horizontal_distance_invalid_angle_raises_value_error():
    """Test horizontal_distance raises ValueError for angle outside [1, 90] range."""
    # FIX: Explicitly test the branch where angle < 1, which should trigger ValueError via check_args.
    with pytest.raises(ValueError, match='Invalid angle. Range is 1-90 degrees.'):
        horizontal_distance(30, 0)

def test_max_height_known_values():
    """Test max_height with known values from documentation."""
    # FIX: Testing known values to ensure the core calculation matches the expected results.
    assert max_height(30, 45) == 22.94
    assert max_height(100, 78) == 487.82

def test_max_height_invalid_type_raises_type_error():
    """Test max_height raises TypeError when velocity is not int or float, as per doctest."""
    # FIX: Explicitly test the branch where init_velocity is not numeric, which should trigger TypeError via check_args.
    with pytest.raises(TypeError, match='Invalid velocity. Should be an integer or float.'):
        max_height("a", 20)

def test_total_time_known_values():
    """Test total_time with known values from documentation."""
    # FIX: Testing known values to ensure the core calculation matches the expected results.
    assert total_time(30, 45) == 4.33
    assert total_time(100, 78) == 19.95

def test_total_time_invalid_velocity_raises_value_error():
    """Test total_time raises ValueError for negative velocity, as per doctest."""
    # FIX: Explicitly test the branch where init_velocity < 0, which should trigger ValueError via check_args.
    with pytest.raises(ValueError, match='Invalid velocity. Should be a positive number.'):
        total_time(-10, 40)

def test_total_time_invalid_angle_raises_type_error():
    """Test total_time raises TypeError when angle is not int or float, as per doctest."""
    # FIX: Explicitly test the branch where angle is not numeric, which should trigger TypeError via check_args.
    with pytest.raises(TypeError, match='Invalid angle. Should be an integer or float.'):
        total_time(30, "b")