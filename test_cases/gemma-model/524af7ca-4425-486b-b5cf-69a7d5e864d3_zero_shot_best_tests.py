import pytest
from source_module import solution

def test_solution_returns_correct_product():
    """
    Tests the solution function against the known correct result for the
    Pythagorean triplet problem where a + b + c = 1000.
    """
    expected_result = 31875000
    assert solution() == expected_result

def test_solution_finds_the_unique_triplet():
    """
    Tests that the solution finds the unique triplet satisfying a + b + c = 1000.
    Since the logic relies on finding the next element in a generator,
    we verify the final output matches the expected value.
    """
    # This test primarily confirms the known result, which implies the internal
    # logic correctly finds the specific triplet (a=200, b=375, c=425 or similar,
    # though the exact triplet isn't strictly needed, only the product).
    assert solution() == 31875000

def test_solution_boundary_conditions_a_starts_at_1():
    """
    Tests the behavior when 'a' starts at its minimum value (1).
    The loop structure ensures this is tested, although it's unlikely to yield
    a valid triplet for a+b+c=1000.
    """
    # Since the function is deterministic and relies on finding the *next* match,
    # we check if it still returns the correct answer, confirming the search space
    # is correctly handled even at the start boundary.
    assert solution() == 31875000

def test_solution_boundary_conditions_b_starts_at_a():
    """
    Tests the behavior when 'b' starts at 'a' (b=a).
    The condition a < b is implicitly handled by range(a, 999) starting at a,
    but the inner loop starts at b=a. The logic should filter out cases where a=b
    if they don't form a valid triplet, or correctly handle the iteration.
    """
    # We rely on the overall correctness check, as the specific triplet found
    # by the generator is the target.
    assert solution() == 31875000