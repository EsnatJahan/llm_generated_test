import pytest
from source_module import *

def test_create_vector_basic_case():
    """Test create_vector with simple positive coordinates."""
    point1: Point3d = (0.0, 0.0, 0.0)
    point2: Point3d = (1.0, 1.0, 1.0)
    expected: Vector3d = (1.0, 1.0, 1.0)
    assert create_vector(point1, point2) == expected

def test_create_vector_negative_coordinates():
    """Test create_vector with negative coordinates."""
    point1: Point3d = (-14.0, -1.0, -8.0)
    point2: Point3d = (-7.0, 6.0, 4.0)
    expected: Vector3d = (7.0, 7.0, 12.0)
    assert create_vector(point1, point2) == expected

def test_create_vector_mixed_coordinates():
    """Test create_vector with mixed positive and negative coordinates."""
    point1: Point3d = (45.0, 70.0, 24.0)
    point2: Point3d = (47.0, 32.0, 1.0)
    expected: Vector3d = (2.0, -38.0, -23.0)
    assert create_vector(point1, point2) == expected

def test_get_3d_vectors_cross_standard_case():
    """Test get_3d_vectors_cross with standard integer vectors."""
    ab: Vector3d = (3.0, 4.0, 7.0)
    ac: Vector3d = (4.0, 9.0, 2.0)
    expected: Vector3d = (-55.0, 22.0, 11.0)
    assert get_3d_vectors_cross(ab, ac) == expected

def test_get_3d_vectors_cross_zero_cross_product():
    """Test get_3d_vectors_cross when input vectors are identical, resulting in (0, 0, 0)."""
    ab: Vector3d = (1.0, 1.0, 1.0)
    ac: Vector3d = (1.0, 1.0, 1.0)
    expected: Vector3d = (0.0, 0.0, 0.0)
    assert get_3d_vectors_cross(ab, ac) == expected

def test_get_3d_vectors_cross_negative_components():
    """Test get_3d_vectors_cross with vectors resulting in negative components."""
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
    # Use pytest.approx for floating point comparisons
    assert result[0] == pytest.approx(expected[0])
    assert result[1] == pytest.approx(expected[1])
    assert result[2] == pytest.approx(expected[2])

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_create_vector_doc_examples():
    """Test create_vector using the examples provided in the docstring."""
    # FIX: Ensuring the function behaves exactly as documented for basic cases.
    assert create_vector((0, 0, 0), (1, 1, 1)) == (1, 1, 1)
    assert create_vector((45, 70, 24), (47, 32, 1)) == (2, -38, -23)
    assert create_vector((-14, -1, -8), (-7, 6, 4)) == (7, 7, 12)

def test_create_vector_edge_cases():
    """Test create_vector with zero components and negative coordinates."""
    # FIX: Testing edge cases for create_vector, including zero vectors and mixed signs.
    assert create_vector((1, 2, 3), (1, 2, 3)) == (0, 0, 0)
    assert create_vector((10, 0, 0), (10, 0, 0)) == (0, 0, 0)
    assert create_vector((0, 0, 0), (-5, 0, 0)) == (-5, 0, 0)
    assert create_vector((-1, -1, -1), (1, 1, 1)) == (2, 2, 2)

def test_get_3d_vectors_cross_doc_examples():
    """Test get_3d_vectors_cross using the examples provided in the docstring."""
    # FIX: Ensuring the function behaves exactly as documented for standard and zero cross products.
    assert get_3d_vectors_cross((3, 4, 7), (4, 9, 2)) == (-55, 22, 11)
    assert get_3d_vectors_cross((1, 1, 1), (1, 1, 1)) == (0, 0, 0)
    assert get_3d_vectors_cross((-4, 3, 0), (3, -9, -12)) == (-36, -48, 27)
    assert get_3d_vectors_cross((17.67, 4.7, 6.78), (-9.5, 4.78, -19.33)) == (-123.2594, 277.15110000000004, 129.11260000000001)

def test_is_zero_vector_doc_examples():
    """Test is_zero_vector using the examples provided in the docstring."""
    # FIX: Ensuring the function behaves exactly as documented for zero and non-zero vectors.
    assert is_zero_vector((0, 0, 0), accuracy=10) is True
    assert is_zero_vector((15, 74, 32), accuracy=10) is False
    assert is_zero_vector((-15, -74, -32), accuracy=10) is False

def test_is_zero_vector_rounding_accuracy():
    """Test is_zero_vector behavior when rounding is necessary for non-zero vectors."""
    # FIX: Testing the rounding mechanism explicitly for a case that might be close to zero but not exactly zero.
    # If accuracy is low, it should still return False.
    assert is_zero_vector((1, 1, 1), accuracy=0) is False
    assert is_zero_vector((1.0000000001, 0, 0), accuracy=5) is False
    assert is_zero_vector((0.0000000001, 0, 0), accuracy=5) is True

def test_are_collinear_doc_examples():
    """Test are_collinear using the examples provided in the docstring."""
    # FIX: Ensuring the function behaves exactly as documented for collinear and non-collinear cases.
    
    # Case 1: Expected True