import pytest
from source_module import solution

def test_solution_example_36():
    """Test the solution for n=36, expecting the known result 1620."""
    assert solution(36) == 1620

def test_solution_example_126():
    """Test the solution for n=126, expecting the known result 66780."""
    assert solution(126) == 66780

def test_solution_small_n_no_triplet():
    """Test a small N where no Pythagorean triplet exists (e.g., N=10)."""
    # For N=10, a+b+c=10, a<b<c. Possible (a,b,c): (2,3,5) -> sum=10, but 2^2+3^2=13 != 5^2.
    # The loop range is range(1, 10//3) = range(1, 3), so a=1, 2.
    # If a=1: b = (100 - 2*1*10) // (20 - 2*1) = 80 // 18 (not integer)
    # If a=2: b = (100 - 2*2*10) // (20 - 2*2) = 60 // 16 (not integer)
    # Since no triplet exists for N=10, the function should return the initial value, -1.
    assert solution(10) == -1

def test_solution_n_where_triplet_exists_but_not_unique():
    """
    Test a value of N where multiple potential triplets might exist, ensuring the function
    returns the maximum product found, as per the logic: product = max(product, candidate).
    We test N=60, which has (5, 12, 13) -> sum=30 (not 60).
    Let's find a known case. The next smallest is (6, 8, 10) -> sum=24.
    Let's test N=24.
    a < 24/3 = 8. a=3: b = (24^2 - 2*3*24) // (2*24 - 2*3) = (576 - 144) // (48 - 6) = 432 // 42 (not integer)
    a=4: b = (576 - 2*4*24) // (48 - 8) = (576 - 192) // 40 = 384 // 40 (not integer)
    a=6: b = (576 - 2*6*24) // (48 - 12) = (576 - 288) // 36 = 288 // 36 = 8. c = 24 - 6 - 8 = 10. 6^2+8^2=36+64=100=10^2. Triplet (6, 8, 10). Product = 6*8*10 = 480.
    """
    assert solution(24) == 480

def test_solution_boundary_case_minimum_n():
    """Test the smallest possible N that can form a triplet (N=12, triplet (3, 4, 5) sum=12)."""
    # N=12. Loop range(1, 12//3) = range(1, 4). a=1, 2, 3.
    # a=3: b = (144 - 2*3*12) // (24 - 6) = (144 - 72) // 18 = 72 // 18 = 4. c = 12 - 3 - 4 = 5. 3^2+4^2=25=5^2. Product = 3*4*5 = 60.
    assert solution(12) == 60

def test_solution_n_where_no_solution_is_found():
    """Test a value of N that is large but known not to yield a triplet."""
    # Test N=10