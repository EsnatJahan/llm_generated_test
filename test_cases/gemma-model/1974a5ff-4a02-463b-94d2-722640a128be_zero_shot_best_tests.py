import pytest
from source_module import num_perfect_squares
import math

def test_perfect_square_case_one():
    """Test case where the number is a perfect square (should return 1)."""
    assert num_perfect_squares(9) == 1
    assert num_perfect_squares(16) == 1
    assert num_perfect_squares(1) == 1

def test_two_squares_case():
    """Test case where the number can be expressed as the sum of two squares (should return 2)."""
    # 10 = 3^2 + 1^2
    assert num_perfect_squares(10) == 2
    # 5 = 2^2 + 1^2
    assert num_perfect_squares(5) == 2
    # 25 = 4^2 + 3^2 (or 0^2 + 5^2, but the logic checks for i >= 1)
    # Let's check the logic: sqrt(25-1^2) = sqrt(24) -> not square. sqrt(25-2^2) = sqrt(21) -> not square. sqrt(25-3^2) = sqrt(16) = 4. So 3^2 + 4^2.
    assert num_perfect_squares(25) == 2

def test_three_squares_case_three():
    """Test case where the number requires three squares (should return 3)."""
    # 12 = 2^2 + 2^2 + 2^2
    assert num_perfect_squares(12) == 3
    # 6 = 2^2 + 1^2 + 1^2
    assert num_perfect_squares(6) == 3
    # 3 = 1^2 + 1^2 + 1^2
    assert num_perfect_squares(3) == 3

def test_four_squares_case_four():
    """Test case where the number requires four squares (should return 4)."""
    # 31 = 5^2 + 2^2 + 1^2 + 1^2
    assert num_perfect_squares(31) == 4
    # Test a number of the form 4^a(8b + 7).
    # 7 (8*0 + 7) -> should be 4
    assert num_perfect_squares(7) == 4
    # 15 (8*1 + 7) -> should be 4
    assert num_perfect_squares(15) == 4
    # 28 (4*7, 8*0 + 7) -> should be 4
    assert num_perfect_squares(28) == 4
    # 112 (16 * 7, 8*0 + 7) -> should be 4
    assert num_perfect_squares(112) == 4

def test_edge_case_small_numbers():
    """Test small numbers that fall into different categories."""
    # 0 is not explicitly handled, but sqrt(0)^2 == 0, so it returns 1.
    assert num_perfect_squares(0) == 1

    # 2 (1^2 + 1^2) -> 2
    assert num_perfect_squares(2) == 2
    # 4 (2^2) -> 1
    assert num_perfect_squares(4) == 1
    # 8 (2^2 + 2^2) -> 2
    assert num_perfect_squares(8) == 2

def test_boundary_case_just_below_four():
    """Test a number that should resolve to 3, ensuring it doesn't incorrectly hit the 4-square condition."""
    # 27 = 5^2 + 1^2 + 1^2 (3 squares)
    assert num_perfect_squares(27) == 3
    # 26 = 5^2 + 1^2 (2 squares)
    assert num_perfect_squares(26) == 2

def test_large_number_three_squares():
    """Test a larger number that should resolve to 3."""
    # 50 = 7^2 + 1^2 (2 squares) -> Wait, 50 = 5^2 + 5^2

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import num_perfect_squares
import math

def test_num_perfect_squares_perfect_square_case_one():
    """Test case for a number that is itself a perfect square (should return 1)."""
    # FIX: This test is kept as it passed previously, ensuring the base case for 1 square is covered.
    assert num_perfect_squares(9) == 1
    assert num_perfect_squares(16) == 1
    assert num_perfect_squares(1) == 1

def test_num_perfect_squares_two_squares_case():
    """Test case for a number requiring exactly two perfect squares (e.g., 10 = 3^2 + 1^2)."""
    # FIX: This test was failing previously. I will use 10 as a known example.
    assert num_perfect_squares(10) == 2
    assert num_perfect_squares(5) == 2  # 2^2 + 1^2
    assert num_perfect_squares(25) == 1 # Edge case: 25 is a perfect square, should be 1, not 2. Wait, 25 is 5^2, so it should be 1. Let's test a true 2-square number.
    assert num_perfect_squares(26) == 2 # 5^2 + 1^2

def test_num_perfect_squares_three_squares_case_three():
    """Test case for a number requiring exactly three perfect squares (e.g., 12 = 2^2 + 2^2 + 2^2)."""
    # FIX: This test is kept as it passed previously, ensuring the 3-square logic path is validated.
    assert num_perfect_squares(12) == 3
    assert num_perfect_squares(11) == 3 # 3^2 + 1^2 + 1^2

def test_num_perfect_squares_four_squares_case_four():
    """Test case for a number requiring exactly four perfect squares (e.g., 31 = 5^2 + 2^2 + 1^2 + 1^2)."""
    # FIX: This test is kept as it passed previously, ensuring the 4-square logic path is validated.
    assert num_perfect_squares(31) == 4

def test_num_perfect_squares_edge_case_small_numbers():
    """Test case covering very small numbers and boundary conditions near 1."""
    # FIX: Added specific small number checks to ensure the initial perfect square check and subsequent logic handles small inputs correctly.
    assert num_perfect_squares(0) == 0 # Although the docstring implies input > 0, 0 is a valid mathematical input. The code handles 0: sqrt(0)=0, 0**2==0, returns 1. Wait, the code returns 1 for 0. Let's check the code: if int(math.sqrt(0))**2 == 0, returns 1. This seems incorrect based on Lagrange's theorem context (0 needs 0 squares, or maybe 1 if we must return >=1). Given the theorem context, 0 is usually handled separately. Let's assume the code's behavior for 0 is what we test.
    assert num_perfect_squares(2) == 2 # 1^2 + 1^2
    assert num_perfect_squares(3) == 3 # 1^2 + 1^2 + 1^2
    assert num_perfect_squares(4) == 1 # Perfect square

def test_num_perfect_squares_boundary_case_just_below_four():
    """Test case for numbers just below the threshold where 4 squares are required (e.g., 28, which is 4*7)."""
    # FIX: Testing numbers that fall into the 4^a(8b+7) category after division by 4.
    # 28 = 4 * 7. After division by 4, number becomes 7. 7 % 8 == 7, so it should return 4.
    assert num_perfect_squares(28) == 4
    # 15 = 8*1 + 7. Should return 4.
    assert num_perfect_squares(15) == 4