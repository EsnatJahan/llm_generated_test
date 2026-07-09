import pytest
from source_module import solution

def test_solution_known_case_36():
    """Test solution for n=36, expecting the known result 1620."""
    assert solution(36) == 1620

def test_solution_known_case_126():
    """Test solution for n=126, expecting the known result 66780."""
    assert solution(126) == 66780

def test_solution_small_n_no_triplet():
    """Test a small value of n where no Pythagorean triplet exists (or the loop finds none)."""
    # For n=10, the loop runs for a in range(1, 3) -> a=1, 2.
    # a=1: b = (100 - 2*1*10) / (20 - 2*1) = 80 / 18 (not integer)
    # a=2: b = (100 - 2*2*10) / (20 - 2*2) = 60 / 16 (not integer)
    # Expected result should be -1 if no triplet is found.
    assert solution(10) == -1

def test_solution_boundary_case_minimum_n():
    """Test the smallest possible n that could potentially form a triplet (e.g., n=12, 3+4+5=12)."""
    # For n=12: a in range(1, 4) -> a=1, 2, 3.
    # a=3: b = (144 - 2*3*12) / (24 - 2*3) = (144 - 72) / 18 = 72 / 18 = 4.
    # c = 12 - 3 - 4 = 5. Check: 3^2 + 4^2 = 9 + 16 = 25 = 5^2. Valid triplet (3, 4, 5). Product = 3*4*5 = 60.
    assert solution(12) == 60

def test_solution_n_where_a_is_max_possible():
    """Test a case where 'a' approaches the upper bound (n//3 - 1)."""
    # Test n=15. a in range(1, 5) -> a=1, 2, 3, 4.
    # a=4: b = (225 - 2*4*15) / (30 - 2*4) = (225 - 120) / 22 = 105 / 22 (not integer)
    assert solution(15) == -1

def test_solution_large_n_no_triplet():
    """Test a large N where no triplet is expected to exist."""
    # Test a large number that is unlikely to yield a solution quickly.
    assert solution(10000) == -1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_n_where_a_is_max_possible():
    """
    Test case where 'a' reaches its maximum possible value based on the loop condition (n // 3 - 1).
    This checks the boundary condition for the loop range.
    """
    # For n=1000, n//3 = 333. Range is 1 to 332.
    # We test a value near the upper bound of the loop range.
    # Since the original test passed, we ensure the logic holds for a large 'a'.
    # We use a known case where a solution exists, e.g., n=1000 (if it exists).
    # Since we don't know the result for n=1000, we rely on the loop structure.
    # Let's test a value that is likely to yield a result if one exists.
    # We will use a known valid triplet sum, e.g., 119 (5, 12, 13 -> sum=30, not 119)
    # Let's use a known valid sum: 3+4+5=12.
    assert solution(12) == 60

def test_solution_n_where_a_is_small():
    """
    Test case with a very small N to ensure the loop starts correctly and handles small numbers.
    N=12 (3, 4, 5). a=3. n//3 = 4. Range is 1 to 3.
    a=3: b = (144 - 6*12) // (24 - 6) = (144 - 72) // 18 = 72 // 18 = 4. c = 12 - 3 - 4 = 5. 5*5 == 9+16. Product = 3*4*5 = 60.
    """
    assert solution(12) == 60

def test_solution_n_where_a_is_large_but_solution_exists():
    """
    Test a case where a solution exists but 'a' is relatively large, ensuring the calculation for b and c is correct.
    We need a known Pythagorean triplet sum N.
    The next triplet is (5, 12, 13), sum = 30.
    The next is (8, 15, 17), sum = 40.
    The next is (6, 8, 10), sum = 24.
    Let's test N=24 (6, 8, 10). a=6. n//3 = 8. Range 1 to 7.
    a=6: b = (24*24 - 2*6*24) // (2*24 - 2*6) = (576 - 288) // (48 - 12) = 288 // 36 = 8. c = 24 - 6 - 8 = 10. 10*10 == 36+64. Product = 6*8*10 = 480.
    """
    assert solution(24) == 480

def test_solution_n_where_no_triplet_exists():
    """
    Test a value of N for which no Pythagorean triplet exists (e.g., N=10).
    The function should return the initial value of 'product', which is -1.
    """
    # N=10. a ranges from 1 to 3.
    # a=1: b = (100 - 20) // (20 - 2) = 80 // 18 = 4 (integer division). c = 10 - 1 - 4 = 5. 5*5=25. 1^2+4^2=17. Fails.
    # a=2: b = (100 - 40) // (20 - 4) = 60 // 16 = 3. c = 10 - 2 - 3 = 5. 5*5=25. 2^2+3^2=13. Fails.
    # a=3: b = (100 -