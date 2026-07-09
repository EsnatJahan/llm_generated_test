import pytest
from source_module import polygonal_num

def test_polygonal_num_zero_index_triangle():
    """Tests the base case for polygonal_num(0, 3) which should return 0."""
    assert polygonal_num(0, 3) == 0

def test_polygonal_num_known_case_triangle():
    """Tests the known case polygonal_num(3, 3) which should return 6."""
    assert polygonal_num(3, 3) == 6

def test_polygonal_num_known_case_square():
    """Tests the known case polygonal_num(5, 4) which should return 25."""
    assert polygonal_num(5, 4) == 25

def test_polygonal_num_known_case_pentagon():
    """Tests the known case polygonal_num(2, 5) which should return 5."""
    assert polygonal_num(2, 5) == 5

def test_polygonal_num_negative_num_raises_value_error():
    """Tests that a negative 'num' input raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(-1, 3)

def test_polygonal_num_zero_sides_raises_value_error():
    """Tests that zero 'sides' input raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(1, 0)

def test_polygonal_num_one_side_raises_value_error():
    """Tests that one 'side' input raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(1, 1)

def test_polygonal_num_boundary_case_minimum_valid_inputs():
    """Tests the boundary condition where num=0 and sides=3 (minimum valid inputs)."""
    assert polygonal_num(0, 3) == 0

def test_polygonal_num_positive_num_triangle():
    """Tests a general case for a triangle (sides=3). Formula: (3-2)*num^2 - (3-4)*num / 2 = num^2 + num / 2"""
    # For num=1: (1^2 + 1) / 2 = 1
    assert polygonal_num(1, 3) == 1
    # For num=4: (4^2 + 4) / 2 = 24 / 2 = 12
    assert polygonal_num(4, 3) == 12

def test_polygonal_num_positive_num_square():
    """Tests a general case for a square (sides=4). Formula: (4-2)*num^2 - (4-4)*num / 2 = 2*num^2 / 2 = num^2"""
    # For num=3: 3^2 = 9
    assert polygonal_num(3, 4) == 9
    # For num=5: 5^2 = 25
    assert polygonal_num(5, 4) == 25

def test_polygonal_num_positive_num_pentagon():
    """Tests a general case for a pentagon (sides=5). Formula: (5-2)*num^2 - (5-4)*num / 2 = 3*num^2 - num / 2"""
    # For num=1: 3*1^2 - 1/2 = 2.5 (Wait, the formula must yield an integer result based on the implementation)
    # Implementation check: ((5 - 2) * num**2 - (5 - 4) * num) // 2 = (3 * num**2 - num) // 2
    # For num=1: (3*1 - 1) // 2 = 2 // 2 = 1
    assert polygonal_num(1, 5) == 1
    # For num=2: (3*4 - 2) // 2 = 10 // 2 = 5 (Matches known case polygonal_num(2, 5) == 5)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import polygonal_num

def test_polygonal_num_known_cases_verification():
    """
    FIX: Verifying the known correct values provided in the documentation to ensure core logic is sound.
    polygonal_num(0, 3) -> 0
    polygonal_num(3, 3) -> 6
    polygonal_num(5, 4) -> 25
    polygonal_num(2, 5) -> 5
    """
    assert polygonal_num(0, 3) == 0
    assert polygonal_num(3, 3) == 6
    assert polygonal_num(5, 4) == 25
    assert polygonal_num(2, 5) == 5

def test_polygonal_num_boundary_case_minimum_sides():
    """
    FIX: Testing the boundary condition where sides = 3 (triangle) and num is a positive integer.
    This ensures the formula works correctly for the smallest valid 'sides' input.
    For sides=3, the formula simplifies to (3-2)*num^2 - (3-4)*num // 2 = num^2 + num // 2.
    """
    # Test num=1, sides=3: (1^2 + 1) // 2 = 1
    assert polygonal_num(1, 3) == 1
    # Test num=2, sides=3: (2^2 + 2) // 2 = 3
    assert polygonal_num(2, 3) == 3
    # Test num=4, sides=3: (4^2 + 4) // 2 = 10
    assert polygonal_num(4, 3) == 10

def test_polygonal_num_boundary_case_minimum_num():
    """
    FIX: Testing the boundary condition where num = 0 (the zeroth polygonal number).
    This is covered by the doctest but explicitly testing it ensures robustness.
    """
    # Test num=0, sides=4 (Square): ((4-2)*0^2 - (4-4)*0) // 2 = 0
    assert polygonal_num(0, 4) == 0
    # Test num=0, sides=5 (Pentagon): ((5-2)*0^2 - (5-4)*0) // 2 = 0
    assert polygonal_num(0, 5) == 0

def test_polygonal_num_negative_num_raises_value_error():
    """
    FIX: Verifying that a negative 'num' input correctly raises a ValueError, as specified in doctests.
    We use pytest.raises to assert the exception type and message.
    """
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(-1, 3)

    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(-5, 5)

def test_polygonal_num_invalid_sides_too_small():
    """
    FIX: Verifying that sides < 3 correctly raises a ValueError, as specified in doctests.
    We test sides=2 (the smallest invalid side count).
    """
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(1, 2)

    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(10, 1)

def test_polygonal_num_large_inputs():
    """
    FIX: Testing with larger inputs to ensure the quadratic formula handles larger numbers correctly.
    Test a larger number for a standard polygon (e.g., Hexagon, sides=6).
    Formula for sides=6: (6-2)*num^2 - (6-4)*num // 2 = 4*num^2 - num
    Test num=5: 4*(25) - 5 = 100 - 5 = 95
    """
    # Test num=5, sides=6
    assert polygonal_num(5, 6) == 95