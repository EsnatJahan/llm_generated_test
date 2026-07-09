import pytest
from source_module import sort_colors

def test_sort_colors_empty_list():
    """Test sorting an empty list."""
    nums = []
    sort_colors(nums)
    assert nums == []

def test_sort_colors_all_red():
    """Test sorting a list containing only red (0)."""
    nums = [0, 0, 0]
    sort_colors(nums)
    # Expected order: [0, 0, 0] (since 0 is red, and the logic seems to place 0s first)
    # Let's trace:
    # k=0, v=0. nums[0]=2. v<2 (0<2) -> nums[j]=1 (nums[0]=1), j=1. v==0 -> nums[i]=0 (nums[0]=0), i=1. nums=[0, 0, 2]
    # k=1, v=0. nums[1]=2. v<2 (0<2) -> nums[j]=1 (nums[1]=1), j=2. v==0 -> nums[i]=0 (nums[1]=0), i=2. nums=[0, 0, 2]
    # k=2, v=0. nums[2]=2. v<2 (0<2) -> nums[j]=1 (nums[2]=1), j=3. v==0 -> nums[i]=0 (nums[2]=0), i=3. nums=[0, 0, 1] (This seems wrong based on the logic)
    # Re-evaluating the logic based on the provided code structure:
    # The code modifies nums in place, and it seems to be trying to place 0s, then 1s, then 2s.
    # 0 -> Red, 1 -> White, 2 -> Blue.
    # The requirement is Red (0), White (1), Blue (2).
    # The code seems to map:
    # v=0 (Red): nums[i] = 0
    # v<2 (0 or 1): nums[j] = 1
    # v=2 (Blue): nums[k] = 2 (This is the only assignment for v=2)

    # Let's trace [0, 0, 0] again carefully:
    # Initial: nums = [0, 0, 0], i=0, j=0
    # k=0, v=0: nums[0]=2. v<2 (0<2) -> nums[0]=1, j=1. v==0 -> nums[0]=0, i=1. nums=[0, 0, 0] (nums[0] is set to 0 twice, effectively)
    # k=1, v=0: nums[1]=2. v<2 (0<2) -> nums[1]=1, j=2. v==0 -> nums[1]=0, i=2. nums=[0, 0, 0]
    # k=2, v=0: nums[2]=2. v<2 (0<2) -> nums[2]=1, j=3. v==0 -> nums[2]=0, i=3. nums=[0, 0, 0]
    # Final nums: [0, 0, 0] (The logic seems flawed or relies on specific index management that results in the original values being overwritten by 0s if v=0)
    # Given the goal is R(0), W(1), B(2), and the code only explicitly sets 0s to 0s, and 1s to 1s (via nums[j]=1), and 2s are set to 2s (via nums[k]=2), we test the result based on the code's execution.
    
    # Based on the code:
    # If v=0: nums[i] = 0
    # If v<2 (i.e., v=1): nums[j] = 1
    # If v=2: nums[k] = 2 (This is the only assignment for v=2)

    # Trace [0, 0, 0]:
    # k=0, v=0: nums[0]=2. v<2 -> nums[0]=1, j=1. v==0 -> nums[0]=0, i=1. nums=[0, 0, 0]