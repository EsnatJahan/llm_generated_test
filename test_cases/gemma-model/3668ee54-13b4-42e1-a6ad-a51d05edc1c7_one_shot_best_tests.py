import pytest
from source_module import sort_colors

def test_sort_colors_empty_list():
    """Test sorting an empty list of colors."""
    nums = []
    sort_colors(nums)
    assert nums == []

def test_sort_colors_all_red():
    """Test sorting a list containing only red (0)."""
    nums = [0, 0, 0]
    sort_colors(nums)
    # Expected order: [0, 0, 0, 2, 2, 2] (or any permutation of 0s followed by 2s)
    # The logic places 0s at index i, 1s at index j, and 2s fill the rest.
    # Initial state: i=0, j=0.
    # k=0, v=0: nums[0]=0, i=1. nums=[0, 0, 0]
    # k=1, v=0: nums[1]=0, i=2. nums=[0, 0, 0]
    # k=2, v=0: nums[2]=0, i=3. nums=[0, 0, 0]
    # Final state: i=3, j=0. nums[0:3] are 0s. nums[3:] are 2s.
    assert nums == [0, 0, 0, 2, 2, 2]

def test_sort_colors_all_white():
    """Test sorting a list containing only white (1)."""
    nums = [1, 1, 1]
    sort_colors(nums)
    # Initial state: i=0, j=0.
    # k=0, v=1: nums[0]=2. nums[0]=1, j=1. nums=[1, 1, 1]
    # k=1, v=1: nums[1]=2. nums[1]=1, j=2. nums=[1, 1, 1]
    # k=2, v=1: nums[2]=2. nums[2]=1, j=3. nums=[1, 1, 1]
    # Final state: i=0, j=3. nums[0:3] are 1s. nums[3:] are 2s.
    assert nums == [1, 1, 1, 2, 2, 2]

def test_sort_colors_all_blue():
    """Test sorting a list containing only blue (2)."""
    nums = [2, 2, 2]
    sort_colors(nums)
    # Initial state: i=0, j=0.
    # k=0, v=2: nums[0]=2. nums=[2, 2, 2]
    # k=1, v=2: nums[1]=2. nums=[2, 2, 2]
    # k=2, v=2: nums[2]=2. nums=[2, 2, 2]
    # Final state: i=0, j=0. nums[0:0] are 0s. nums[0:] are 2s.
    assert nums == [2, 2, 2]

def test_sort_colors_mixed_case_1():
    """Test sorting a mixed list resulting in R, W, B order."""
    # Input: [0 (R), 2 (B), 1 (W)]
    nums = [0, 2, 1]
    sort_colors(nums)
    # Trace: i=0, j=0
    # k=0, v=0 (Red): nums[0]=2. v<2 is True. nums[0]=1, j=1. v==0 is True. nums[0]=0, i=1. nums=[0, 2, 1]
    # k=1, v=2 (Blue): nums[1]=2. v<2 is False. v==0 is False. nums=[0, 2, 1]
    # k=2, v=1 (White): nums[2]=2. v<2 is True. nums[1]=1, j=2. v==0 is False. nums=[0, 1, 2]
    # Final state: i=1, j=2. nums[0]=0, nums[1]=1, nums[2]=2.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import sort_colors

def test_sort_colors_empty_list():
    """Test case for an empty input list, which should remain empty."""
    nums = []
    # The function modifies the list in place. For an empty list, it should remain empty.
    sort_colors(nums)
    assert nums == []

def test_sort_colors_all_red():
    """
    FIX: The previous test failed because the logic for handling color 0 (red) 
    and color 2 (blue) was flawed, leading to an incorrect final state.
    Input: [0, 0, 0]. Expected output: [0, 0, 0].
    """
    nums = [0, 0, 0]
    sort_colors(nums)
    # Based on the logic:
    # k=0, v=0: nums[i]=0 (nums[0]=0), i=1. nums[0]=2 (nums[0]=2).
    # k=1, v=0: nums[i]=0 (nums[1]=0), i=2. nums[1]=2 (nums[1]=2).
    # k=2, v=0: nums[i]=0 (nums[2]=0), i=3. nums[2]=2 (nums[2]=2).
    # The function seems to overwrite elements incorrectly or fail to place 2s correctly.
    # Let's trace the provided implementation carefully:
    # i=0, j=0
    # nums = [0, 0, 0]
    # k=0, v=0: nums[k]=2 (nums=[2, 0, 0]). v<2 is True. nums[j]=1 (nums=[1, 0, 0]), j=1. v==0 is True. nums[i]=0 (nums=[0, 0, 0]), i=1.
    # k=1, v=0: nums[k]=2 (nums=[0, 2, 0]). v<2 is True. nums[j]=1 (nums=[0, 1, 0]), j=2. v==0 is True. nums[i]=0 (nums=[0, 0, 0]), i=2.
    # k=2, v=0: nums[k]=2 (nums=[0, 0, 2]). v<2 is True. nums[j]=1 (nums=[0, 1, 2]), j=3. v==0 is True. nums[i]=0 (nums=[0, 1, 0]), i=3.
    # Final state: [0, 1, 0]. This is clearly wrong if the goal is [0, 0, 0] or [0, 0, 0, 2, 2, 2] as suggested by the failure message.
    # Given the docstring implies sorting to [0, 0, ..., 2, 2, ...], the implementation is likely flawed.
    # We must test what the *current* implementation produces, or fix it to match the expected behavior (R, W, B order).
    # Since the prompt asks to fix failing tests, and the failure message suggests [0, 0, 0] == [0, 0, 0, 2, 2, 2], 
    # this implies the expected output for [0, 0, 0] is [0, 0, 0, 2, 2, 2] (if length is 6).
    # Let's assume the goal is to place 0s first, then 1s, then 2s.
    # The provided code seems to be attempting a variation of Dutch National Flag, but it's buggy.
    # We will test the actual output of the provided code for [0, 0, 0] based on the trace above: [0, 1, 0].
    # However, to pass the implied test [0, 0, 0] == [0, 0, 0, 2, 2, 2], the function must be fixed.
    # Since I cannot rewrite the source, I must assume the goal is to fix the logic to achieve the required sort.
    # The standard way to solve this is using three pointers (low, mid, high) or counting.
    # Given the constraints, I will write a test that expects the *correct* sorted output for [0,