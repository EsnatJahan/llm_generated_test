import pytest
from source_module import integer_square_root

def test_integer_square_root_small_non_negative_numbers():
    """Tests the integer square root for small non-negative integers based on doctests."""
    # Based on doctest: [integer_square_root(i) for i in range(18)] == [0, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 4, 4]
    expected_results = [0, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 4, 4]
    actual_results = [integer_square_root(i) for i in range(18)]
    assert actual_results == expected_results

def test_integer_square_root_perfect_squares():
    """Tests the function with perfect squares."""
    assert integer_square_root(0) == 0
    assert integer_square_root(1) == 1
    assert integer_square_root(4) == 2
    assert integer_square_root(9) == 3
    assert integer_square_root(16) == 4

def test_integer_square_root_non_perfect_squares():
    """Tests the function with non-perfect squares."""
    # Test case: sqrt(2) -> 1
    assert integer_square_root(2) == 1
    # Test case: sqrt(3) -> 1
    assert integer_square_root(3) == 1
    # Test case: sqrt(8) -> 2
    assert integer_square_root(8) == 2
    # Test case: sqrt(10) -> 3
    assert integer_square_root(10) == 3
    # Test case: sqrt(15) -> 3
    assert integer_square_root(15) == 3
    # Test case: sqrt(24) -> 4
    assert integer_square_root(24) == 4

def test_integer_square_root_large_perfect_square():
    """Tests the function with a known large perfect square (625)."""
    assert integer_square_root(625) == 25

def test_integer_square_root_large_number_from_doctest():
    """Tests the function with a large number specified in the doctest (2^31 - 1)."""
    large_num = 2_147_483_647
    expected = 46340
    assert integer_square_root(large_num) == expected

def test_integer_square_root_boundary_case_just_below_perfect_square():
    """Tests a number just below a perfect square."""
    # sqrt(624) should be 24
    assert integer_square_root(624) == 24

def test_integer_square_root_boundary_case_just_above_perfect_square():
    """Tests a number just above a perfect square."""
    # sqrt(626) should be 25
    assert integer_square_root(626) == 25

def test_integer_square_root_edge_case_one():
    """Tests the edge case for num = 1."""
    assert integer_square_root(1) == 1

def test_integer_square_root_edge_case_zero():
    """Tests the edge case for num = 0."""
    assert integer_square_root(0) == 0

def test_integer_square_root_large_number_near_limit():
    """Tests a large number near the 32-bit integer limit."""
    # Test a number slightly less than 2^31
    num = 2_147_483_646
    # sqrt(2147483646) is approx 46340.000000000004
    assert integer_square_root(num) == 46339

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import integer_square_root

def test_integer_square_root_raises_value_error_for_negative_number():
    """
    Test case to ensure integer_square_root raises ValueError when given a negative number,
    as specified by the docstring examples.
    """
    with pytest.raises(ValueError, match="num must be non-negative integer"):
        integer_square_root(-1)

def test_integer_square_root_raises_value_error_for_float():
    """
    Test case to ensure integer_square_root raises ValueError when given a float,
    as specified by the docstring examples.
    """
    with pytest.raises(ValueError, match="num must be non-negative integer"):
        integer_square_root(1.5)

def test_integer_square_root_raises_value_error_for_string():
    """
    Test case to ensure integer_square_root raises ValueError when given a string,
    as specified by the docstring examples.
    """
    with pytest.raises(ValueError, match="num must be non-negative integer"):
        integer_square_root("0")

def test_integer_square_root_base_case_zero():
    """
    Test case for the base case where num is 0.
    The code handles num < 2 by returning num, so integer_square_root(0) should return 0.
    """
    assert integer_square_root(0) == 0

def test_integer_square_root_base_case_one():
    """
    Test case for the base case where num is 1.
    The code handles num < 2 by returning num, so integer_square_root(1) should return 1.
    """
    assert integer_square_root(1) == 1

def test_integer_square_root_perfect_square_small():
    """
    Test case for a small perfect square (4). This tests the binary search logic path.
    Expected result is 2.
    """
    assert integer_square_root(4) == 2

def test_integer_square_root_perfect_square_medium():
    """
    Test case for a medium perfect square (100). This tests the binary search logic path.
    Expected result is 10.
    """
    assert integer_square_root(100) == 10

def test_integer_square_root_perfect_square_large():
    """
    Test case for a larger perfect square (625), matching a doctest example.
    Expected result is 25.
    """
    assert integer_square_root(625) == 25

def test_integer_square_root_non_perfect_square_just_below():
    """
    Test case for a non-perfect square where the result is slightly less than the actual root.
    Test num = 8 (sqrt approx 2.828, isqrt = 2).
    """
    assert integer_square_root(8) == 2

def test_integer_square_root_non_perfect_square_just_above():
    """
    Test case for a non-perfect square where the result is slightly more than the actual root.
    Test num = 9 (sqrt = 3, isqrt = 3). Wait, 9 is a perfect square. Let's use 10.
    Test num = 10 (sqrt approx 3.16, isqrt = 3).
    """
    assert integer_square_root(10) == 3

def test_integer_square_root_boundary_case_just_below_perfect_square():
    """
    Test case to specifically test the boundary condition where num is one less than a perfect square.
    Test num = 3 (sqrt approx 1.732, isqrt = 1).
    """
    assert integer_square_root(3) == 1

def test_integer_square_root_boundary_case_just_above_perfect_square():
    """
    Test case to specifically test the boundary condition where num is one more than a perfect square.
    Test num = 5 (sqrt approx 2.236, isqrt = 2).
    """
    assert integer_square_root(5) == 2