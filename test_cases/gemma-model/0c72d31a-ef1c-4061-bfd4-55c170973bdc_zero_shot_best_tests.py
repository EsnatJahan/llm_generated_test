import pytest
from source_module import polygonal_num

def test_polygonal_num_base_case_triangle():
    """Tests the 0th polygonal number for a triangle (sides=3)."""
    # Based on doctest: polygonal_num(0, 3) == 0
    assert polygonal_num(0, 3) == 0

def test_polygonal_num_known_case_triangle():
    """Tests a known case for a triangle (sides=3, num=3)."""
    # Based on doctest: polygonal_num(3, 3) == 6
    assert polygonal_num(3, 3) == 6

def test_polygonal_num_known_case_quadrilateral():
    """Tests a known case for a quadrilateral (sides=4, num=5)."""
    # Based on doctest: polygonal_num(5, 4) == 25
    assert polygonal_num(5, 4) == 25

def test_polygonal_num_known_case_pentagon():
    """Tests a known case for a pentagon (sides=5, num=2)."""
    # Based on doctest: polygonal_num(2, 5) == 5
    assert polygonal_num(2, 5) == 5

def test_polygonal_num_zero_num():
    """Tests the case where num is 0 for a polygon (should always be 0)."""
    # Test with a different valid side count (e.g., square, sides=4)
    assert polygonal_num(0, 4) == 0

def test_polygonal_num_positive_num_triangle():
    """Tests a positive num for a triangle (sides=3, num=1)."""
    # Formula check for sides=3: ((3-2)*num^2 - (3-4)*num) // 2 = 1*num^2 - (-1)*num // 2 = num^2 + num // 2
    # For num=1: 1^2 + 1 = 2 (This is the 1st triangular number)
    assert polygonal_num(1, 3) == 2

def test_polygonal_num_positive_num_square():
    """Tests a positive num for a square (sides=4, num=1)."""
    # Formula check for sides=4: ((4-2)*num^2 - (4-4)*num) // 2 = 2*num^2 - 0*num // 2 = num^2
    # For num=1: 1^2 = 1
    assert polygonal_num(1, 4) == 1

def test_polygonal_num_positive_num_pentagon():
    """Tests a positive num for a pentagon (sides=5, num=1)."""
    # Formula check for sides=5: ((5-2)*num^2 - (5-4)*num) // 2 = 3*num^2 - 1*num // 2
    # For num=1: 3*1^2 - 1*1 = 2
    assert polygonal_num(1, 5) == 2

def test_polygonal_num_negative_num_raises_value_error():
    """Tests that a negative 'num' raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(-1, 3)

def test_polygonal_num_zero_sides_raises_value_error():
    """Tests that sides=0 raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(1, 0)

def test_polygonal_num_invalid_negative_sides_raises_value_error():
    """Tests that negative sides raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(1, 2)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import polygonal_num

def test_polygonal_num_negative_num_raises_value_error():
    # FIX: Test the boundary condition where num is negative, which should raise a ValueError according to the docstring.
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(-1, 3)

def test_polygonal_num_negative_sides_raises_value_error():
    # FIX: Test the boundary condition where sides is less than 3 (e.g., sides=2), which should raise a ValueError.
    with pytest.raises(ValueError, match="Invalid input: num must be >= 0 and sides must be >= 3."):
        polygonal_num(1, 2)

def test_polygonal_num_zero_num_triangle():
    # This test covers the base case for num=0 and sides=3, explicitly checking the doctest.
    assert polygonal_num(0, 3) == 0

def test_polygonal_num_known_case_triangle():
    # This test covers the doctest case polygonal_num(3, 3) == 6.
    assert polygonal_num(3, 3) == 6

def test_polygonal_num_known_case_quadrilateral():
    # This test covers the doctest case polygonal_num(5, 4) == 25.
    assert polygonal_num(5, 4) == 25

def test_polygonal_num_known_case_pentagon():
    # This test covers the doctest case polygonal_num(2, 5) == 5.
    assert polygonal_num(2, 5) == 5

def test_polygonal_num_positive_num_triangle():
    # FIX: This was a failing test. Test a positive num with sides=3.
    # Formula check for n=1, s=3: ((3-2)*1^2 - (3-4)*1) // 2 = (1*1 - (-1)*1) // 2 = (1 + 1) // 2 = 1.
    assert polygonal_num(1, 3) == 1

def test_polygonal_num_positive_num_square():
    # This test covers a positive num with sides=4 (square numbers).
    # Formula check for n=1, s=4: ((4-2)*1^2 - (4-4)*1) // 2 = (2*1 - 0*1) // 2 = 2 // 2 = 1.
    assert polygonal_num(1, 4) == 1

def test_polygonal_num_larger_positive_num_triangle():
    # FIX: Test a larger positive number for the triangle case (sides=3).
    # Formula check for n=4, s=3: ((3-2)*4^2 - (3-4)*4) // 2 = (1*16 - (-1)*4) // 2 = (16 + 4) // 2 = 10.
    assert polygonal_num(4, 3) == 10

def test_polygonal_num_larger_positive_num_pentagon():
    # FIX: Test a larger positive number for the pentagon case (sides=5).
    # Formula check for n=3, s=5: ((5-2)*3^2 - (5-4)*3) // 2 = (3*9 - 1*3) // 2 = (27 - 3) // 2 = 24 // 2 = 12.
    assert polygonal_num(3, 5) == 12

def test_polygonal_num_zero_num_high_sides():
    # FIX: Test num=0 with a high number of sides (e.g., sides=6).
    # Formula check for n=0, s=6: ((6-2)*0^2 - (6-4)*0) // 2 = 0.
    assert polygonal_num(0, 6) == 0