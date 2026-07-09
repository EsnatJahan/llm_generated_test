import pytest
from source_module import solution

def test_solution_docstring_example():
    """
    Test the solution function with the example provided in the docstring: solution(50) should return 4.
    """
    assert solution(50) == 4

def test_solution_small_limit_boundary():
    """
    Test the solution function with a very small limit where few or no sums are possible.
    Since the smallest prime is 2, the smallest sum is 2^2 + 2^3 + 2^4 = 4 + 8 + 16 = 28.
    """
    # Limit 28 should yield 0, as the smallest sum is 28, and the function counts numbers *less than* limit.
    assert solution(28) == 0

def test_solution_limit_just_above_smallest_sum():
    """
    Test the solution function for a limit just above the smallest possible sum (28).
    If limit is 29, only 28 should be counted if it's generated, but the function counts numbers < limit.
    The smallest sum is 28. If limit=29, only 28 is < 29.
    """
    # Based on the problem description, 28 is the smallest.
    assert solution(29) == 1

def test_solution_limit_matching_known_case():
    """
    Test the solution function with a limit that is exactly 50, confirming the known result.
    """
    assert solution(50) == 4

def test_solution_larger_limit():
    """
    Test the solution function with a larger limit to ensure the counting mechanism works correctly.
    We expect the count to increase as the limit increases.
    """
    # This test relies on the implementation being correct for larger numbers,
    # although calculating the exact expected value manually is complex.
    # We check that the result is positive and reasonable.
    result = solution(1000)
    assert result > 0

def test_solution_large_limit_boundary():
    """
    Test the solution function with a very large limit.
    The result should be significantly larger than for small limits.
    """
    # Test with a limit significantly larger than 50 million, though the implementation
    # seems optimized for limits up to 50 million.
    result = solution(50000000)
    assert result > 4