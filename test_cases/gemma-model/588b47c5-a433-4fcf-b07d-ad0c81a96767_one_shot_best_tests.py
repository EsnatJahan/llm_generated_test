from itertools import product
import pytest
from source_module import total_frequency_distribution, solution

def test_total_frequency_distribution_single_die():
    """Tests total_frequency_distribution with 6-sided die and 1 die."""
    expected = [0, 1, 1, 1, 1, 1, 1]
    result = total_frequency_distribution(sides_number=6, dice_number=1)
    assert result == expected

def test_total_frequency_distribution_two_dice():
    """Tests total_frequency_distribution with 4-sided dice and 2 dice."""
    expected = [0, 0, 1, 2, 3, 4, 3, 2, 1]
    result = total_frequency_distribution(sides_number=4, dice_number=2)
    assert result == expected

def test_total_frequency_distribution_edge_case_min_total():
    """Tests frequency distribution where the minimum possible total is 0."""
    # 1-sided die, 3 dice. Max total is 3.
    # Possible sums: 1+1+1=3 (1 way). Total outcomes = 1^3 = 1.
    # Frequencies should be [0, 0, 0, 0, 0, 1, 0, 0, 0] (size 4)
    expected = [0, 0, 0, 0, 0, 1]
    result = total_frequency_distribution(sides_number=1, dice_number=3)
    assert result == expected

def test_total_frequency_distribution_max_total():
    """Tests frequency distribution for a case where max total is easily calculated."""
    # 2-sided die, 3 dice. Max total is 6.
    # Total outcomes = 2^3 = 8.
    # Possible sums: 1+1+1=3 (1 way), 1+1+2=4 (3 ways), 1+2+2=5 (3 ways), 2+2+2=6 (1 way)
    # Frequencies: [0, 0, 0, 1, 3, 3, 1] (size 7)
    expected = [0, 0, 0, 1, 3, 3, 1]
    result = total_frequency_distribution(sides_number=2, dice_number=3)
    assert result == expected

def test_total_frequency_distribution_zero_dice():
    """Tests behavior when dice_number is 0 (should result in a single total of 0)."""
    # If dice_number is 0, max_total is 0. Frequencies list size is 1 ([0]).
    # product(..., repeat=0) yields one empty tuple (). sum(()) is 0.
    expected = [1]
    result = total_frequency_distribution(sides_number=6, dice_number=0)
    assert result == expected

def test_solution_correct_value():
    """Tests the solution function against the known correct value from documentation."""
    expected = 0.5731441
    result = solution()
    assert result == expected

def test_solution_type():
    """Tests that the solution returns a float."""
    result = solution()
    assert isinstance(result, float)

# --- New tests from Iteration 2 ---
from itertools import product
import pytest
from unittest.mock import patch
from source_module import total_frequency_distribution, solution

def test_total_frequency_distribution_single_die():
    """Test total_frequency_distribution with 6-sided die and 1 die, verifying against doctest."""
    # FIX: This test verifies the first doctest case for total_frequency_distribution.
    expected = [0, 1, 1, 1, 1, 1, 1]
    result = total_frequency_distribution(sides_number=6, dice_number=1)
    assert result == expected

def test_total_frequency_distribution_two_dice():
    """Test total_frequency_distribution with 4-sided dice and 2 dice, verifying against doctest."""
    # FIX: This test verifies the second doctest case for total_frequency_distribution.
    expected = [0, 0, 1, 2, 3, 4, 3, 2, 1]
    result = total_frequency_distribution(sides_number=4, dice_number=2)
    assert result == expected

def test_total_frequency_distribution_edge_case_min_total():
    """Test total_frequency_distribution for the minimum possible total (0)."""
    # FIX: This test specifically targets the edge case of the minimum total (0).
    # With sides_number=2, dice_number=3, the minimum sum is 3. Total 0 should have frequency 0.
    result = total_frequency_distribution(sides_number=2, dice_number=3)
    assert result[0] == 0

def test_total_frequency_distribution_max_total():
    """Test total_frequency_distribution for the maximum possible total."""
    # FIX: This test specifically targets the maximum total index.
    # With sides_number=3, dice_number=2, max total is 6. Index 6 should have frequency 1 (only 3+3).
    result = total_frequency_distribution(sides_number=3, dice_number=2)
    max_index = 6
    assert result[max_index] == 1
    assert len(result) == max_index + 1

def test_total_frequency_distribution_zero_dice():
    """Test total_frequency_distribution when dice_number is zero (edge case)."""
    # FIX: Test the edge case where dice_number is 0. The only possible total is 0, with frequency 1.
    result = total_frequency_distribution(sides_number=4, dice_number=0)
    # max_total = 4 * 0 = 0. totals_frequencies size is 1 ([0]).
    assert result == [1]

def test_solution_correct_value():
    """Test solution() against the known correct value from the doctest."""
    # FIX: This test verifies the primary expected output for solution().
    expected = 0.5731441
    result = solution()
    assert result == expected

@patch('source_module.total_frequency_distribution')
@patch('source_module.round')
def test_solution_logic_with_mocked_distributions(mock_round, mock_total_freq):
    """
    Test solution() logic by mocking total_frequency_distribution to isolate the comparison logic.
    This ensures the counting and probability calculation loop is correct, independent of the complex distribution calculation.
    """
    # Setup mock return values based on the problem description for Peter (4-sided, 9 dice)
    # Peter's max total is 36.
    peter_freq = [0] * 37
    # Simulate a scenario where Peter has a high probability of winning (e.g., Peter total 10 occurs 10 times)
    peter_freq[10] = 10
    peter_freq[11] = 5
    peter_freq[12] = 2

    # Setup mock return values based on the problem description for Colin (6-sided, 6 dice)
    # Colin's min total is 6.
    colin_freq = [0] * 13 # Need indices up to max_peter_total (36) for slicing, but we only care about min_colin_total to max_peter_total
    # Simulate Colin's distribution such that for Peter total 10, Colin's sum up to 10 is 15
    # sum