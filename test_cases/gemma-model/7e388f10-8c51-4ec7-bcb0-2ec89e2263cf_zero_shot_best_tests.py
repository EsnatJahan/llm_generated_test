import pytest
from source_module import equilibrium_index

def test_equilibrium_index_example_from_docstring():
    """Test the main example provided in the docstring."""
    arr = [-7, 1, 5, 2, -4, 3, 0]
    # Expected output is 3 based on the documentation
    assert equilibrium_index(arr) == 3

def test_equilibrium_index_all_equal_elements():
    """Test case where all elements are equal (should find an equilibrium index)."""
    arr = [1, 1, 1, 1, 1]
    # For [1, 1, 1, 1, 1]:
    # i=0: left_sum=0, total_sum=4. 0 != 4. left_sum becomes 1.
    # i=1: left_sum=1, total_sum=3. 1 != 3. left_sum becomes 2.
    # i=2: left_sum=2, total_sum=2. 2 == 2. Returns 2.
    assert equilibrium_index(arr) == 2

def test_equilibrium_index_no_equilibrium_index_increasing():
    """Test case where the array is strictly increasing (should return -1)."""
    arr = [1, 2, 3, 4, 5]
    # For [1, 2, 3, 4, 5], total_sum=15
    # i=0 (val=1): total_sum=14. left_sum=0. 0 != 14. left_sum=1.
    # i=1 (val=2): total_sum=12. left_sum=1. 1 != 12. left_sum=3.
    # i=2 (val=3): total_sum=9. left_sum=3. 3 != 9. left_sum=6.
    # i=3 (val=4): total_sum=5. left_sum=6. 6 != 5. left_sum=10.
    # i=4 (val=5): total_sum=0. left_sum=10. 10 != 0. left_sum=15.
    # Returns -1.
    assert equilibrium_index(arr) == -1

def test_equilibrium_index_no_equilibrium_index_decreasing():
    """Test case where the array is strictly decreasing (should return -1)."""
    arr = [5, 4, 3, 2, 1]
    # For [5, 4, 3, 2, 1], total_sum=15
    # i=0 (val=5): total_sum=10. left_sum=0. 0 != 10. left_sum=5.
    # i=1 (val=4): total_sum=6. left_sum=5. 5 != 6. left_sum=9.
    # i=2 (val=3): total_sum=3. left_sum=9. 9 != 3. left_sum=12.
    # i=3 (val=2): total_sum=1. left_sum=12. 12 != 1. left_sum=14.
    # i=4 (val=1): total_sum=0. left_sum=14. 14 != 0. left_sum=15.
    # Returns -1.
    assert equilibrium_index(arr) == -1

def test_equilibrium_index_equilibrium_at_start():
    """Test case where the equilibrium index is 0."""
    arr = [10, 5, 5]
    # total_sum = 20
    # i=0 (val=10): total_sum=10. left_sum=0. 0 == 10 is False. left_sum=10.
    # i=1 (val=5): total_sum=5. left_sum=10. 10 == 5 is False. left_sum=15.
    # i=2 (val=5): total_sum=0. left_sum=15. 15 == 0 is False. left_sum=20.
    # Wait, let's re-trace based on the logic:
    # arr = [10,