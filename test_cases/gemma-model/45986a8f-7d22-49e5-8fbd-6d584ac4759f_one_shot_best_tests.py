import pytest
from source_module import bead_sort

def test_bead_sort_empty_list():
    """Test bead_sort with an empty list."""
    assert bead_sort([]) == []

def test_bead_sort_already_sorted():
    """Test bead_sort when the input array is already sorted."""
    input_arr = [1, 2, 3, 4]
    # Expected behavior: If sorted, the final state should be [1, 1, 1, 1] if max_num=4, 
    # but the implementation logic needs careful tracing.
    # Let's trace: arr=[1, 2, 3, 4]. max_num=4. grid is 4x4.
    # Drop beads:
    # col 0 (num=1): grid[0][0] = 1
    # col 1 (num=2): grid[0][1] = 1, grid[1][1] = 1
    # col 2 (num=3): grid[0][2] = 1, grid[1][2] = 1, grid[2][2] = 1
    # col 3 (num=4): grid[0][3]=1, grid[1][3]=1, grid[2][3]=1, grid[3][3]=1
    # Fall:
    # Row 0 sum=4. grid[0] becomes [1, 1, 1, 1] (since col < 4 for all)
    # Row 1 sum=3. grid[1] becomes [1, 1, 1, 0] (since col < 3 for 0, 1, 2)
    # Row 2 sum=2. grid[2] becomes [1, 1, 0, 0] (since col < 2 for 0, 1)
    # Row 3 sum=1. grid[3] becomes [1, 0, 0, 0] (since col < 1 for 0)
    # Expected result based on implementation: [[1, 1, 1, 1], [1, 1, 1, 0], [1, 1, 0, 0], [1, 0, 0, 0]]
    expected = [[1, 1, 1, 1], [1, 1, 1, 0], [1, 1, 0, 0], [1, 0, 0, 0]]
    assert bead_sort(input_arr) == expected

def test_bead_sort_single_element():
    """Test bead_sort with a single element."""
    assert bead_sort([5]) == [1]

def test_bead_sort_all_same_element():
    """Test bead_sort when all elements are the same."""
    input_arr = [3, 3, 3]
    # max_num = 3. grid is 3x3.
    # Drop beads: 3 beads in each column. grid becomes all 1s.
    # Fall: Each row sum is 3. Each row becomes [1, 1, 1].
    expected = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
    assert bead_sort(input_arr) == expected

def test_bead_sort_mixed_elements():
    """Test bead_sort with a mix of small and large elements."""
    input_arr = [1, 3, 2]
    # max_num = 3. grid is 3x3.
    # Drop beads:
    # col 0 (num=1): grid[0][0] = 1
    # col 1 (num=3): grid[0][1]=1, grid[1][1]=1, grid[2][1]=1
    # col 2 (num=2): grid[0][2]=1, grid[1][2]=1
    # Grid state after drop:
    # Row 0: [1, 1, 1]
    # Row 1: [0, 1, 1]
    # Row 2: [0, 1, 0]
    # Fall:
    # Row 0 sum=3. grid[0] becomes [1, 1, 1] (col < 3 for all)
    #