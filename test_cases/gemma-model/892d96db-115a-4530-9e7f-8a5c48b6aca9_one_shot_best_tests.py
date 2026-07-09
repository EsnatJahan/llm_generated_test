import pytest
from source_module import num_trees

def test_num_trees_n_equals_0():
    """Test the base case for n=0, which should return 1 (empty tree)."""
    assert num_trees(0) == 1

def test_num_trees_n_equals_1():
    """Test the base case for n=1, which should return 1."""
    assert num_trees(1) == 1

def test_num_trees_n_equals_2():
    """Test the case for n=2. Expected result is 2."""
    # F(2) = F(0)*F(1) + F(1)*F(0) = 1*1 + 1*1 = 2
    assert num_trees(2) == 2

def test_num_trees_n_equals_3():
    """Test the example case for n=3. Expected result is 5."""
    # F(3) = F(0)*F(2) + F(1)*F(1) + F(2)*F(0) = 1*2 + 1*1 + 2*1 = 5
    assert num_trees(3) == 5

def test_num_trees_n_equals_4():
    """Test the case for n=4. Expected result is 14."""
    # F(4) = F(0)*F(3) + F(1)*F(2) + F(2)*F(1) + F(3)*F(0)
    # F(4) = 1*5 + 1*2 + 2*1 + 5*1 = 5 + 2 + 2 + 5 = 14
    assert num_trees(4) == 14

def test_num_trees_n_equals_5():
    """Test the case for n=5. Expected result is 42."""
    # F(5) = 42 (Catalan number C_4)
    assert num_trees(5) == 42

def test_num_trees_large_n():
    """Test with a moderately larger value to ensure DP calculation holds."""
    # For n=10, the expected result is 1679
    assert num_trees(10) == 1679

def test_num_trees_type_check():
    """Test that the function returns an integer."""
    result = num_trees(5)
    assert isinstance(result, int)