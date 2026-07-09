import pytest
from source_module import max_sliding_window
import collections

def test_example_case():
    """
    Tests the example case provided in the docstring: nums = [1,3,-1,-3,5,3,6,7], k = 3.
    Expected result: [3,3,5,5,6,7]
    """
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window(nums, k) == expected

def test_basic_case_all_increasing():
    """
    Tests a case where the array is strictly increasing.
    nums = [1, 2, 3, 4, 5], k = 3.
    Expected result: [3, 4, 5]
    """
    nums = [1, 2, 3, 4, 5]
    k = 3
    expected = [3, 4, 5]
    assert max_sliding_window(nums, k) == expected

def test_basic_case_all_decreasing():
    """
    Tests a case where the array is strictly decreasing.
    nums = [5, 4, 3, 2, 1], k = 3.
    Expected result: [5, 4, 3]
    """
    nums = [5, 4, 3, 2, 1]
    k = 3
    expected = [5, 4, 3]
    assert max_sliding_window(nums, k) == expected

def test_case_with_duplicates():
    """
    Tests a case involving duplicate numbers.
    nums = [1, 2, 3, 2, 1], k = 3.
    Window 1: [1, 2, 3] -> Max 3
    Window 2: [2, 3, 2] -> Max 3
    Window 3: [3, 2, 1] -> Max 3
    Expected result: [3, 3, 3]
    """
    nums = [1, 2, 3, 2, 1]
    k = 3
    expected = [3, 3, 3]
    assert max_sliding_window(nums, k) == expected

def test_case_with_negative_numbers():
    """
    Tests a case involving negative numbers.
    nums = [-1, -3, -1, 5, 3], k = 2.
    Window 1: [-1, -3] -> Max -1
    Window 2: [-3, -1] -> Max -1
    Window 3: [-1, 5] -> Max 5
    Window 4: [5, 3] -> Max 5
    Expected result: [-1, -1, 5, 5]
    """
    nums = [-1, -3, -1, 5, 3]
    k = 2
    expected = [-1, -1, 5, 5]
    assert max_sliding_window(nums, k) == expected

def test_edge_case_k_equals_one():
    """
    Tests the edge case where k equals 1. The result should be the array itself.
    nums = [1, 2, 3, 4], k = 1.
    Expected result: [1, 2, 3, 4]
    """
    nums = [1, 2, 3, 4]
    k = 1
    expected = [1, 2, 3, 4]
    assert max_sliding_window(nums, k) == expected

def test_edge_case_k_equals_length_of_nums():
    """
    Tests the edge case where k equals the length of nums.
    nums = [1, 2, 3, 4], k = 4.
    Expected result: [4]
    """
    nums = [1, 2, 3, 4]
    k = 4
    expected = [4]
    assert max_sliding_window(nums, k) == expected

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import patch
from source_module import max_sliding_window

def test_example_case():
    """
    FIX: Test the specific example provided in the docstring to ensure the logic handles mixed positive and negative numbers correctly.
    nums = [1,3,-1,-3,5,3,6,7], k = 3. Expected: [3,3,5,5,6,7]
    """
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window(nums, k) == expected

def test_empty_nums():
    """
    FIX: Test the edge case where the input list nums is empty.
    The function should return the empty list if nums is empty.
    """
    nums = []
    k = 2
    expected = []
    assert max_sliding_window(nums, k) == expected

def test_k_equals_one():
    """
    FIX: Test the edge case where k=1. The result should be the list itself.
    """
    nums = [1, 2, 3, 4, 5]
    k = 1
    expected = [1, 2, 3, 4, 5]
    assert max_sliding_window(nums, k) == expected

def test_k_equals_length_of_nums():
    """
    FIX: Test the edge case where k equals the length of nums.
    There should only be one window, and the max should be the max of the whole array.
    """
    nums = [1, 2, 3, 4, 5]
    k = 5
    # The loop runs, queue fills up to size 5. Then res.append(max(queue)) runs once.
    expected = [5]
    assert max_sliding_window(nums, k) == expected

def test_case_with_duplicates():
    """
    FIX: Test a case with duplicate numbers to ensure the deque correctly handles duplicates and max calculation.
    """
    nums = [1, 2, 1, 3, 2, 4]
    k = 3
    # [1, 2, 1] -> max=2. Queue=[1, 2, 1] -> pop(1), push(3). res=[2]
    # [2, 1, 3] -> max=3. Queue=[2, 1, 3] -> pop(2), push(2). res=[2, 3]
    # [1, 3, 2] -> max=3. Queue=[1, 3, 2] -> pop(1), push(4). res=[2, 3, 3]
    # Final: Queue=[3, 2, 4] -> max=4. res=[2, 3, 3, 4]
    expected = [2, 3, 3, 4]
    assert max_sliding_window(nums, k) == expected

def test_case_with_negative_numbers():
    """
    FIX: Test a case involving negative numbers to ensure max calculation works correctly with negatives.
    """
    nums = [-1, -3, 5, -2, 4]
    k = 3
    # [-1, -3, 5] -> max=5. Queue=[-1, -3, 5] -> pop(-1), push(-2). res=[5]
    # [-3, 5, -2] -> max=5. Queue=[-3, 5, -2] -> pop(-3), push(4). res=[5, 5]
    # [5, -2, 4] -> max=5. Queue=[5, -2, 4] -> pop(5), push(None - loop ends)
    # Final: Queue=[-2, 4] -> max=4. res=[5, 5, 5, 4] (Wait, tracing carefully)
    # 1. num=-1: Q=[-1]
    # 2. num=-3: Q=[-1, -3]
    # 3. num=5: Q=[-1, -3, 5]. len=3. res.append(max([-1,-3,5])=5).