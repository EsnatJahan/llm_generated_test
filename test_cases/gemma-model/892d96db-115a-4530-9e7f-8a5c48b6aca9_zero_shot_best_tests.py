import pytest
from source_module import num_trees

def test_num_trees_n_equals_0():
    """Test the base case where n=0. Expected result should be 1 (empty tree)."""
    assert num_trees(0) == 1

def test_num_trees_n_equals_1():
    """Test the base case where n=1. Expected result should be 1."""
    assert num_trees(1) == 1

def test_num_trees_n_equals_2():
    """Test for n=2. Expected result based on the recurrence/example: 2 unique BSTs."""
    # F(2) = F(0)*F(1) + F(1)*F(0) = 1*1 + 1*1 = 2
    assert num_trees(2) == 2

def test_num_trees_n_equals_3():
    """Test for n=3. Expected result is 5, as per the docstring example."""
    # F(3) = F(0)*F(2) + F(1)*F(1) + F(2)*F(0) = 1*2 + 1*1 + 2*1 = 5
    assert num_trees(3) == 5

def test_num_trees_n_equals_4():
    """Test for n=4. Expected result: 14."""
    # F(4) = F(0)F(3) + F(1)F(2) + F(2)F(1) + F(3)F(0)
    # F(4) = 1*5 + 1*2 + 2*1 + 5*1 = 5 + 2 + 2 + 5 = 14
    assert num_trees(4) == 14

def test_num_trees_n_equals_5():
    """Test for n=5. Expected result: 42."""
    # F(5) = 1*14 + 1*5 + 2*2 + 5*1 + 14*1 = 14 + 5 + 4 + 5 + 14 = 42
    assert num_trees(5) == 42

def test_num_trees_larger_n():
    """Test for a slightly larger value of n to ensure the DP logic holds."""
    # Based on the sequence (Catalan numbers C_n), C_6 = 132
    assert num_trees(6) == 132

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import num_trees

def test_num_trees_n_equals_0():
    # FIX: The previous test failed. Based on the DP initialization (dp[0] = 1), 
    # the number of unique BSTs for n=0 should be 1 (the empty tree).
    assert num_trees(0) == 1

def test_num_trees_n_equals_1():
    # This test is kept as it passed previously, verifying the base case F(1)=1.
    assert num_trees(1) == 1

def test_num_trees_n_equals_2():
    # This test is kept as it passed previously, verifying the base case F(2)=2.
    # For n=2: Root 1 -> F(0)*F(1) = 1*1 = 1. Root 2 -> F(1)*F(0) = 1*1 = 1. Total = 2.
    assert num_trees(2) == 2

def test_num_trees_n_equals_3():
    # This test is kept as it passed previously, verifying the example case F(3)=5.
    # For n=3: F(3) = F(0)F(2) + F(1)F(1) + F(2)F(0) = 1*2 + 1*1 + 2*1 = 5.
    assert num_trees(3) == 5

def test_num_trees_n_equals_4():
    # This test is kept as it passed previously, verifying F(4)=14.
    # F(4) = F(0)F(3) + F(1)F(2) + F(2)F(1) + F(3)F(0) = 1*5 + 1*2 + 2*1 + 5*1 = 14.
    assert num_trees(4) == 14

def test_num_trees_n_equals_5():
    # This test is kept as it passed previously, verifying F(5)=42.
    assert num_trees(5) == 42

def test_num_trees_larger_n():
    # This test is kept as it passed previously, ensuring the DP loop handles larger inputs correctly.
    # F(6) should be 132.
    assert num_trees(6) == 132

def test_num_trees_large_input_robustness():
    # FIX: Test with a slightly larger number to ensure the DP approach scales correctly 
    # and doesn't overflow standard integer limits (though Python handles large ints, 
    # this checks the logic flow for larger N).
    # F(7) should be 429.
    assert num_trees(7) == 429

def test_num_trees_negative_input_handling():
    # FIX: Although the problem context implies n >= 0, robust code should handle negative inputs.
    # Based on the implementation, if n < 0, dp size will be <= 0, and dp[-1] will fail or return unexpected results.
    # Since the constraints usually imply n >= 0, we test what happens when n is negative.
    # If n=-1, dp size is 0. dp[0]=1, dp[1]=1 will fail initialization or access.
    # The current code will likely raise an IndexError if n < 0 because dp size is n+1.
    with pytest.raises(IndexError):
        num_trees(-1)
    
    with pytest.raises(IndexError):
        num_trees(-5)