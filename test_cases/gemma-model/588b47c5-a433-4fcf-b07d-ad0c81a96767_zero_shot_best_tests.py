from itertools import product
import pytest
from source_module import total_frequency_distribution, solution

def test_total_frequency_distribution_single_die():
    """
    Tests total_frequency_distribution with 6-sided die and 1 die.
    Based on doctest: total_frequency_distribution(sides_number=6, dice_number=1) == [0, 1, 1, 1, 1, 1, 1]
    """
    result = total_frequency_distribution(sides_number=6, dice_number=1)
    expected = [0, 1, 1, 1, 1, 1, 1]
    assert result == expected

def test_total_frequency_distribution_two_dice():
    """
    Tests total_frequency_distribution with 4-sided dice and 2 dice.
    Based on doctest: total_frequency_distribution(sides_number=4, dice_number=2) == [0, 0, 1, 2, 3, 4, 3, 2, 1]
    """
    result = total_frequency_distribution(sides_number=4, dice_number=2)
    expected = [0, 0, 1, 2, 3, 4, 3, 2, 1]
    assert result == expected

def test_total_frequency_distribution_edge_case_min_total():
    """
    Tests total_frequency_distribution where the minimum possible total is 0 (which is always present).
    Test with 1-sided die (sides=1, dice=3). Max total = 3.
    Faces are [1]. Only possible sum is 3.
    """
    # Sides=1, Dice=3. Faces=[1, 1, 1]. Only total is 3.
    result = total_frequency_distribution(sides_number=1, dice_number=3)
    # Max total is 3. Frequencies should be [0, 0, 0, 1]
    expected = [0, 0, 0, 1]
    assert result == expected

def test_total_frequency_distribution_boundary_condition_max_total():
    """
    Tests total_frequency_distribution for a case where the max total is small.
    Sides=2, Dice=3. Max total = 6. Faces=[1, 2].
    Possible sums: 3 (1+1+1), 4 (1+1+2 permutations), 5 (1+2+2 permutations), 6 (2+2+2).
    """
    result = total_frequency_distribution(sides_number=2, dice_number=3)
    # Manual calculation check:
    # Sum 3: (1,1,1) -> 1 way
    # Sum 4: (1,1,2) permutations -> 3 ways
    # Sum 5: (1,2,2) permutations -> 3 ways
    # Sum 6: (2,2,2) -> 1 way
    # Total count = 1 + 3 + 3 + 1 = 8. Max total index is 6. Length is 7.
    # Expected: [0, 0, 1, 3, 3, 1, 0] (Indices 0 to 6)
    expected = [0, 0, 1, 3, 3, 1, 0]
    assert result == expected

def test_solution_correct_value():
    """
    Tests the solution function against the known correct value from the doctest.
    solution() should return 0.5731441
    """
    expected = 0.5731441
    result = solution()
    assert result == expected

def test_solution_type_check():
    """
    Tests that the solution function returns a float.
    """
    result = solution()
    assert isinstance(result, float)

# --- New tests from Iteration 2 ---
from unittest.mock import Mock
from itertools import product
import pytest
from unittest.mock import patch
from source_module import total_frequency_distribution, solution

def test_total_frequency_distribution_doc_example_1():
    """
    Test total_frequency_distribution using the first doctest example (6-sided die, 1 die).
    This ensures the base case for max_total calculation is correct.
    """
    expected = [0, 1, 1, 1, 1, 1, 1]
    result = total_frequency_distribution(sides_number=6, dice_number=1)
    assert result == expected

def test_total_frequency_distribution_doc_example_2():
    """
    Test total_frequency_distribution using the second doctest example (4-sided die, 2 dice).
    This checks the logic for multiple dice and different sides.
    """
    expected = [0, 0, 1, 2, 3, 4, 3, 2, 1]
    result = total_frequency_distribution(sides_number=4, dice_number=2)
    assert result == expected

def test_total_frequency_distribution_edge_case_min_total():
    """
    Test the minimum possible total for a given configuration.
    For 1 die with sides N, min total is 1.
    """
    # 1 die, 4 sides. Min total is 1. Max total is 4.
    result = total_frequency_distribution(sides_number=4, dice_number=1)
    # Expected: [0, 1, 1, 1, 1] (Total 0, 1, 2, 3, 4)
    assert result == [0, 1, 1, 1, 1]

def test_total_frequency_distribution_boundary_condition_max_total():
    """
    Test the maximum possible total for a given configuration.
    For 4 sides, 2 dice. Max total is 4 * 2 = 8.
    This specifically targets the failure point mentioned in the status report.
    """
    # 4 sides, 2 dice. Max total is 8.
    # Total outcomes: 4*4 = 16.
    # Possible sums: Min 2, Max 8.
    # Sum 2: (1, 1) -> 1 way
    # Sum 3: (1, 2), (2, 1) -> 2 ways
    # Sum 4: (1, 3), (2, 2), (3, 1) -> 3 ways
    # Sum 5: (1, 4), (2, 3), (3, 2), (4, 1) -> 4 ways
    # Sum 6: (2, 4), (3, 3), (4, 2) -> 3 ways
    # Sum 7: (3, 4), (4, 3) -> 2 ways
    # Sum 8: (4, 4) -> 1 way
    # Expected distribution length: 8 + 1 = 9 (indices 0 to 8)
    expected = [0, 0, 1, 2, 3, 4, 3, 2, 1]
    result = total_frequency_distribution(sides_number=4, dice_number=2)
    assert result == expected

def test_solution_correct_value():
    """
    Test the solution function against the known correct value from the doctest.
    This verifies the entire probability calculation logic.
    """
    expected = 0.5731441
    result = solution()
    # Since the function rounds to 7 decimal places, we check for exact match
    assert result == expected

@patch('source_module.total_frequency_distribution')
def test_solution_logic_with_mocked_distributions(mock_tfd):
    """
    Test the core logic of solution() by mocking the results of total_frequency_distribution.
    This isolates the complex summation loop for verification, ensuring the counting logic is sound.
    """
    # Setup mock return values based on known inputs for solution()
    # Peter: 9 four-sided dice (sides=4, dice=9). Max total = 36.
    # Colin: 6 six-sided dice (sides=6, dice=6). Max total = 36.

    # Mock Peter's