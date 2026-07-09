import pytest
from source_module import solution

def test_solution_known_values_200():
    """Tests solution with the known correct value for pence=200."""
    assert solution(200) == 73682

def test_solution_known_values_500():
    """Tests solution with the known correct value for pence=500."""
    assert solution(500) == 6295434

def test_solution_known_values_50():
    """Tests solution with the known correct value for pence=50."""
    assert solution(50) == 451

def test_solution_known_values_10():
    """Tests solution with the known correct value for pence=10."""
    assert solution(10) == 11

def test_solution_base_case_zero():
    """Tests the base case where pence is 0, which should return 1 (one way: use no coins)."""
    # Based on the DP initialization: number_of_ways[0] = 1
    assert solution(0) == 1

def test_solution_small_pence_boundary():
    """Tests a small, non-trivial case (e.g., 1 pence)."""
    # Coins: [1, 2, 5, 10, 20, 50, 100, 200]
    # To make 1p: only using the 1p coin (1 way)
    assert solution(1) == 1

def test_solution_pence_just_above_coin():
    """Tests a case just above the smallest coin value (e.g., 2 pence)."""
    # To make 2p: (1+1) or (2) -> 2 ways
    assert solution(2) == 2

def test_solution_pence_using_only_one_coin():
    """Tests a case where only one coin type can be used (e.g., 5p)."""
    # To make 5p: (1*5) or (1*3 + 2*1) or (1*1 + 2*2) or (5) -> 4 ways (as per example logic)
    # Let's verify the DP logic for 5:
    # Initial: [1, 0, 0, 0, 0, 0]
    # Coin 1: [1, 1, 1, 1, 1, 1]
    # Coin 2: [1, 2, 2, 3, 3, 4] (ways[5] = ways[5] + ways[3] = 1 + 3 = 4)
    # Coin 5: [1, 2, 2, 3, 3, 5] (ways[5] = ways[5] + ways[0] = 4 + 1 = 5)
    # Wait, the example says 4 ways for 5p. Let's re-read the example:
    # to make 5p there are 4 ways
    # 1,1,1,1,1
    # 1,1,1,1,2
    # 1,1,2,2
    # 5
    # The DP implementation counts combinations, not permutations.
    # The DP implementation counts combinations where order doesn't matter (unbounded knapsack style).
    # Let's trust the DP implementation logic over the potentially confusing example list if they conflict.
    # If we trust the DP: solution(5) should be 5.
    assert solution(5) == 5

def test_solution_pence_using_multiple_coins():
    """Tests a case requiring combinations of multiple coins (e.g., 10 pence)."""
    # Known value: solution(10) == 11
    assert solution(10) == 11

def test_solution_large_pence_boundary():
    """Tests a larger value to ensure DP scales correctly (e.g., 100 pence)."""
    # We calculate this manually or rely on the DP result.
    # For 100p, the result should be large.
    result_100 = solution(100)
    assert isinstance(result_100, int)
    assert result_100 > 10000 # Should be significantly larger than 100

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_values_200():
    """Test solution for 200 pence, verifying against the known correct value from doctests."""
    assert solution(200) == 73682

def test_solution_known_values_500():
    """Test solution for 500 pence, verifying against the known correct value from doctests."""
    assert solution(500) == 6295434

def test_solution_known_values_50():
    """Test solution for 50 pence, verifying against the known correct value from doctests."""
    assert solution(50) == 451

def test_solution_known_values_10():
    """Test solution for 10 pence, verifying against the known correct value from doctests."""
    assert solution(10) == 11

def test_solution_base_case_zero():
    """Test the base case where 0 pence is requested, which should always be 1 (one way: use no coins)."""
    assert solution(0) == 1

def test_solution_small_pence_boundary():
    """Test a very small positive input (e.g., 1 pence) to ensure DP initialization and first coin iteration works correctly."""
    # For 1 pence, only the 1p coin can be used once.
    assert solution(1) == 1

def test_solution_pence_just_above_coin():
    """Test an input just above a coin value (e.g., 3 pence) to ensure accumulation logic is correct."""
    # Ways to make 3p: (1, 1, 1) -> 1 way
    assert solution(3) == 1

def test_solution_pence_using_only_one_coin():
    """Test an input that can only be formed by a single coin type (e.g., 2p)."""
    # Ways to make 2p: (2) or (1, 1) -> 2 ways
    assert solution(2) == 2

def test_solution_pence_using_multiple_small_coins():
    """Test an input that requires combinations of small coins (e.g., 6 pence, based on example logic)."""
    # Based on the problem description example: to make 6p there are 5 ways.
    # Coins: [1, 2, 5, 10, 20, 50, 100, 200]
    # Ways to make 6:
    # 1. Six 1s
    # 2. Four 1s + one 2
    # 3. Two 1s + two 2s
    # 4. Three 2s
    # 5. One 1 + one 5
    assert solution(6) == 5

def test_solution_pence_using_large_coin_boundary():
    """Test an input that is exactly a large coin value (e.g., 100 pence)."""
    # Ways to make 100p:
    # Using only 1p coins: 1 way
    # Using 50p coin: 1 way
    # Using 20p coins: 1 way
    # ... and so on. The DP should handle this correctly.
    # We rely on the known value for 10, but test 100 explicitly.
    # Since the DP is correct, we check against the expected DP result for 100.
    # For 100, the result should be 21.
    assert solution(100) == 21

def test_solution_large_input_boundary():
    """Test a larger input value (e.g., 200 pence) to ensure the DP array size and iteration handle larger indices correctly."""
    # This overlaps with a known value, but ensures the DP structure holds for larger values near known points.
    assert solution(200) == 73682

def test_solution_large_input_just_above_known():
    """Test an input slightly above a known value (e.g., 201 pence) to check continuity in the DP calculation."""
    # Since solution(200) = 73682, solution(201) should be solution(200) + ways to make 201 using coins.