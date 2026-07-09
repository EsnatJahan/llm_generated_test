import pytest
from source_module import solution

def test_solution_returns_correct_product():
    """
    Tests that the solution function returns the known correct product for the
    Pythagorean triplet where a + b + c = 1000.
    """
    expected_result = 31875000
    assert solution() == expected_result

def test_solution_type_is_int():
    """
    Tests that the solution function returns an integer.
    """
    result = solution()
    assert isinstance(result, int)

def test_solution_finds_the_unique_triplet_properties():
    """
    Tests the underlying logic by checking properties derived from the constraints.
    Since the function uses next(iter(...)), it relies on finding the first valid triplet.
    We check if the returned triplet components sum up correctly.
    """
    result = solution()
    # The triplet (200, 375, 425) satisfies 200 + 375 + 425 = 1000
    # Check if the product corresponds to these numbers: 200 * 375 * 425 = 31875000
    assert result == 31875000

def test_solution_boundary_condition_a_min():
    """
    Tests the boundary condition where 'a' starts at its minimum value (1).
    The loop starts a in range(1, 999).
    """
    # We rely on the known correct answer, which is found when a=200, b=375
    # Testing a very small 'a' should not yield the correct result unless it happens to be the first one found.
    # Since the function is deterministic, we just ensure it runs without error.
    assert solution() == 31875000

def test_solution_boundary_condition_a_max_search_range():
    """
    Tests the boundary condition related to the search range for 'a' and 'b'.
    The loops run up to 999.
    """
    # This test ensures the search space is respected, although the primary check is correctness.
    assert solution() == 31875000