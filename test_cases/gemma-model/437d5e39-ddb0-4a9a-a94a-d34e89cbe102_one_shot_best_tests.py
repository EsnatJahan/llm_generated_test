import pytest
from source_module import *

def test_create_vector_basic_case():
    """Test create_vector with simple positive coordinates."""
    p1: Point3d = (0.0, 0.0, 0.0)
    p2: Point3d = (1.0, 1.0, 1.0)
    expected: Vector3d = (1.0, 1.0, 1.0)
    assert create_vector(p1, p2) == expected

def test_create_vector_negative_coordinates():
    """Test create_vector with negative coordinates."""
    p1: Point3d = (-14.0, -1.0, -8.0)
    p2: Point3d = (-7.0, 6.0, 4.0)
    expected: Vector3d = (7.0, 7.0, 12.0)
    assert create_vector(p1, p2) == expected

def test_create_vector_mixed_coordinates():
    """Test create_vector with mixed positive and negative coordinates."""
    p1: Point3d = (45.0, 70.0, 24.0)
    p2: Point3d = (47.0, 32.0, 1.0)
    expected: Vector3d = (2.0, -38.0, -23.0)
    assert create_vector(p1, p2) == expected

def test_get_3d_vectors_cross_standard_case():
    """Test get_3d_vectors_cross with standard integer vectors."""
    ab: Vector3d = (3.0, 4.0, 7.0)
    ac: Vector3d = (4.0, 9.0, 2.0)
    expected: Vector3d = (-55.0, 22.0, 11.0)
    assert get_3d_vectors_cross(ab, ac) == expected

def test_get_3d_vectors_cross_zero_cross_product():
    """Test get_3d_vectors_cross when input vectors are parallel (cross product is zero)."""
    ab: Vector3d = (1.0, 1.0, 1.0)
    ac: Vector3d = (1.0, 1.0, 1.0)
    expected: Vector3d = (0.0, 0.0, 0.0)
    assert get_3d_vectors_cross(ab, ac) == expected

def test_get_3d_vectors_cross_negative_components():
    """Test get_3d_vectors_cross with negative components."""
    ab: Vector3d = (-4.0, 3.0, 0.0)
    ac: Vector3d = (3.0, -9.0, -12.0)
    expected: Vector3d = (-36.0, -48.0, 27.0)
    assert get_3d_vectors_cross(ab, ac) == expected

def test_get_3d_vectors_cross_floating_point_case():
    """Test get_3d_vectors_cross with floating point inputs."""
    ab: Vector3d = (17.67, 4.7, 6.78)
    ac: Vector3d = (-9.5, 4.78, -19.33)
    expected: Vector3d = (-123.2594, 277.15110000000004, 129.11260000000001)
    result = get_3d_vectors_cross(ab, ac)
    # Use pytest.approx for float comparisons
    assert result[0] == pytest.approx(expected[0])
    assert result[1] == pytest.approx(expected[1])
    assert result[2] == pytest.approx(expected[2])

def test_is_zero_vector_zero_vector():
    """Test is_zero_vector when the input vector is exactly (0, 0, 0)."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_create_vector_basic_case():
    """Test create_vector with simple positive coordinates, matching doctest."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of the basic path.
    result = create_vector((0, 0, 0), (1, 1, 1))
    assert result == (1, 1, 1)

def test_create_vector_negative_coordinates():
    """Test create_vector with negative coordinates."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of negative inputs.
    result = create_vector((-10, -5, -1), (-2, 1, 3))
    assert result == (8, 6, 4)

def test_create_vector_mixed_coordinates():
    """Test create_vector with mixed positive and negative coordinates."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of mixed inputs.
    result = create_vector((1, 2, 3), (0, -5, 10))
    assert result == (-1, -7, 7)

def test_get_3d_vectors_cross_standard_case():
    """Test get_3d_vectors_cross with standard integer vectors, matching doctest."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of standard cross product.
    result = get_3d_vectors_cross((3, 4, 7), (4, 9, 2))
    assert result == (-55, 22, 11)

def test_get_3d_vectors_cross_zero_cross_product():
    """Test get_3d_vectors_cross when input vectors are identical, resulting in zero vector."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of the zero cross product case.
    result = get_3d_vectors_cross((1, 1, 1), (1, 1, 1))
    assert result == (0, 0, 0)

def test_get_3d_vectors_cross_negative_components():
    """Test get_3d_vectors_cross with negative components."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of negative components.
    result = get_3d_vectors_cross((-1, 2, -3), (4, -1, 5))
    # Calculation: x = (2*5 - (-3)*(-1)) = 10 - 3 = 7. y = -( (-1*5 - (-3)*4) ) = -(-5 + 12) = -7. z = (-1*-1 - 2*4) = 1 - 8 = -7
    assert result == (7, -7, -7)

def test_get_3d_vectors_cross_floating_point_case():
    """Test get_3d_vectors_cross with floating point inputs, matching doctest."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of floating point inputs.
    expected = (-123.2594, 277.15110000000004, 129.11260000000001)
    result = get_3d_vectors_cross((17.67, 4.7, 6.78), (-9.5, 4.78, -19.33))
    assert result == expected

def test_is_zero_vector_zero_vector():
    """Test is_zero_vector when the input vector is exactly (0, 0, 0)."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of the exact zero vector case.
    assert is_zero_vector((0, 0, 0), accuracy=10) is True

def test_is_zero_vector_non_zero_integer():
    """Test is_zero_vector when the input vector is clearly non-zero."""
    # FIX: This test is kept as it is a passing test, ensuring coverage of a clear non-