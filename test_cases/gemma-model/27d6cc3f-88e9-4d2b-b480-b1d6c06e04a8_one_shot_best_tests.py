from math import radians
from math import sin
import pytest
from source_module import check_args, horizontal_distance, max_height, total_time

# Test cases for check_args
def test_check_args_valid_inputs():
    """Test check_args with valid float inputs."""
    check_args(10.0, 45.0)
    check_args(50, 1)

def test_check_args_valid_int_inputs():
    """Test check_args with valid integer inputs."""
    check_args(10, 90)
    check_args(1000, 30)

def test_check_args_invalid_velocity_type():
    """Test check_args raises TypeError for non-numeric velocity."""
    with pytest.raises(TypeError, match="Invalid velocity. Should be an integer or float."):
        check_args("a", 45)

def test_check_args_invalid_angle_type():
    """Test check_args raises TypeError for non-numeric angle."""
    with pytest.raises(TypeError, match="Invalid angle. Should be an integer or float."):
        check_args(10, "b")

def test_check_args_angle_too_large():
    """Test check_args raises ValueError when angle is greater than 90."""
    with pytest.raises(ValueError, match="Invalid angle. Range is 1-90 degrees."):
        check_args(10, 90.1)

def test_check_args_angle_too_small():
    """Test check_args raises ValueError when angle is less than 1."""
    with pytest.raises(ValueError, match="Invalid angle. Range is 1-90 degrees."):
        check_args(10, 0)

def test_check_args_negative_velocity():
    """Test check_args raises ValueError when velocity is negative."""
    with pytest.raises(ValueError, match="Invalid velocity. Should be a positive number."):
        check_args(-10, 45)

# Test cases for horizontal_distance
def test_horizontal_distance_known_case_1():
    """Test horizontal_distance with known values (30, 45)."""
    assert horizontal_distance(30, 45) == 91.77

def test_horizontal_distance_known_case_2():
    """Test horizontal_distance with known values (100, 78)."""
    assert horizontal_distance(100, 78) == 414.76

def test_horizontal_distance_negative_velocity_raises_error():
    """Test horizontal_distance raises ValueError for negative velocity."""
    with pytest.raises(ValueError, match="Invalid velocity. Should be a positive number."):
        horizontal_distance(-1, 20)

def test_horizontal_distance_angle_out_of_range_raises_error():
    """Test horizontal_distance raises ValueError for angle outside [1, 90]."""
    with pytest.raises(ValueError, match="Invalid angle. Range is 1-90 degrees."):
        horizontal_distance(30, 0)
    with pytest.raises(ValueError, match="Invalid angle. Range is 1-90 degrees."):
        horizontal_distance(30, 91)

def test_horizontal_distance_float_inputs():
    """Test horizontal_distance with float inputs."""
    # Test a case not explicitly documented, relying on calculation logic
    # v0=50, angle=30. 2*angle=60 deg. sin(60) = sqrt(3)/2 approx 0.866.
    # Distance = 50^2 * sin(60) / 9.80665 = 2500 * 0.866025 / 9.80665 approx 220.61
    expected = round(50**2 * (3**0.5) / 2 / 9.80665, 2)
    assert horizontal_distance(50.0, 30.0) == expected

# Test cases for max_height
def test_max_height_known_case_1():
    """Test max_height with known values (30, 45)."""
    assert max_height(30, 45) == 22.94

# --- New tests from Iteration 2 ---
from math import radians
from math import sin
import pytest
from unittest.mock import patch
from source_module import horizontal_distance, max_height, total_time, check_args

def test_horizontal_distance_known_values():
    """Test horizontal_distance with known values from documentation."""
    # FIX: Verifying the known correct values provided in the prompt.
    assert horizontal_distance(30, 45) == 91.77
    assert horizontal_distance(100, 78) == 414.76

def test_horizontal_distance_negative_velocity_raises_error():
    """Test horizontal_distance raises ValueError for negative initial velocity."""
    # FIX: Testing the branch in check_args that handles init_velocity < 0.
    with pytest.raises(ValueError, match='Invalid velocity. Should be a positive number.'):
        horizontal_distance(-1, 20)

def test_horizontal_distance_invalid_angle_raises_error():
    """Test horizontal_distance raises ValueError for angle outside [1, 90] range."""
    # FIX: Testing the branch in check_args that handles angle > 90 or angle < 1.
    with pytest.raises(ValueError, match='Invalid angle. Range is 1-90 degrees.'):
        horizontal_distance(30, -20)

def test_max_height_known_values():
    """Test max_height with known values from documentation."""
    # FIX: Verifying the known correct values provided in the prompt.
    assert max_height(30, 45) == 22.94
    assert max_height(100, 78) == 487.82

def test_max_height_invalid_type_raises_error():
    """Test max_height raises TypeError if velocity is not int or float."""
    # FIX: Testing the branch in check_args that handles non-numeric velocity.
    with pytest.raises(TypeError, match='Invalid velocity. Should be an integer or float.'):
        max_height("a", 20)

def test_total_time_known_values():
    """Test total_time with known values from documentation."""
    # FIX: Verifying the known correct values provided in the prompt.
    assert total_time(30, 45) == 4.33
    assert total_time(100, 78) == 19.95

def test_total_time_negative_velocity_raises_error():
    """Test total_time raises ValueError for negative initial velocity."""
    # FIX: Testing the branch in check_args that handles init_velocity < 0.
    with pytest.raises(ValueError, match='Invalid velocity. Should be a positive number.'):
        total_time(-10, 40)

def test_total_time_invalid_angle_raises_error():
    """Test total_time raises TypeError if angle is not int or float."""
    # FIX: Testing the branch in check_args that handles non-numeric angle.
    with pytest.raises(TypeError, match='Invalid angle. Should be an integer or float.'):
        total_time(30, "b")