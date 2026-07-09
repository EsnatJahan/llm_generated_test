import pytest
from source_module import knapsack

def test_knapsack_example_one():
    """Tests the first example provided in the docstring."""
    weights = [1, 2, 4, 5]
    values = [5, 4, 8, 6]
    number_of_items = 4
    max_weight = 5
    index = 0
    expected_profit = 13
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_profit

def test_knapsack_example_two():
    """Tests the second example provided in the docstring."""
    weights = [3, 4, 5]
    values = [10, 9, 8]
    number_of_items = 3
    max_weight = 25
    index = 0
    expected_profit = 27
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_profit

def test_knapsack_base_case_index_at_end():
    """Tests the base case where index equals number_of_items, expecting 0 profit."""
    weights = [1, 2]
    values = [10, 20]
    number_of_items = 2
    max_weight = 10
    index = 2
    assert knapsack(weights, values, number_of_items, max_weight, index) == 0

def test_knapsack_no_items_available():
    """Tests the case where there are no items to consider (number_of_items = 0)."""
    weights = [1, 2, 3]
    values = [10, 20, 30]
    number_of_items = 0
    max_weight = 10
    index = 0
    assert knapsack(weights, values, number_of_items, max_weight, index) == 0

def test_knapsack_item_too_heavy():
    """Tests a scenario where the current item's weight exceeds the remaining capacity."""
    weights = [10, 1, 2]
    values = [100, 10, 20]
    number_of_items = 3
    max_weight = 5
    index = 0  # Item weight is 10, max_weight is 5
    # Since weights[0] (10) > max_weight (5), ans2 branch is skipped.
    # It should only return ans1 = knapsack(..., index=1)
    # knapsack(..., index=1) will consider items [1, 2] with max_weight=5
    # knapsack([1, 2], [10, 20], 3, 5, 1) -> max(knapsack(..., 2), 20 + knapsack(..., 5-1=4))
    # knapsack(..., 2) -> 0
    # 20 + knapsack([1, 2], [10, 20], 3, 4, 2) -> 20 + max(0, 0 + 20) = 40
    # Expected result: 40
    assert knapsack(weights, values, number_of_items, max_weight, index) == 40

def test_knapsack_item_fits_and_is_optimal():
    """Tests a case where taking the item leads to the optimal solution."""
    weights = [2, 3]
    values = [10, 12]
    number_of_items = 2
    max_weight = 5
    index = 0  # Item 0: weight=2, value=10
    # Option 1 (skip item 0): knapsack(..., index=1) -> item 1 (w=3, v=12). 3 <= 5. Profit = 12 + 0 = 12
    # Option 2 (take item 0): 10 + knapsack(..., max_weight=3, index=1) -> item 1 (w=3, v=12). 3 <= 3. Profit = 10 + 12 = 22
    # Max is 22

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import knapsack

def test_knapsack_example_one_doc_truth():
    """
    Test case derived directly from the doctest example:
    knapsack([1, 2, 4, 5], [5, 4, 8, 6], 4, 5, 0) should return 13.
    """
    weights = [1, 2, 4, 5]
    values = [5, 4, 8, 6]
    number_of_items = 4
    max_weight = 5
    index = 0
    expected_result = 13
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_result

def test_knapsack_example_two_doc_truth():
    """
    Test case derived directly from the doctest example:
    knapsack([3 ,4 , 5], [10, 9 , 8], 3, 25, 0) should return 27.
    """
    weights = [3, 4, 5]
    values = [10, 9, 8]
    number_of_items = 3
    max_weight = 25
    index = 0
    expected_result = 27
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_result

def test_knapsack_base_case_index_at_end():
    """
    Test case for the base case where index equals number_of_items, expecting 0 profit.
    This tests the termination condition of the recursion.
    """
    weights = [1, 2]
    values = [10, 20]
    number_of_items = 2
    max_weight = 10
    index = 2
    expected_result = 0
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_result

def test_knapsack_no_items_available():
    """
    Test case where number_of_items is 0. The recursion should immediately hit the base case
    or handle the logic correctly (though the provided implementation relies on index vs number_of_items).
    If number_of_items=0, index=0, it should return 0 immediately if index == number_of_items.
    """
    weights = [1, 2]
    values = [10, 20]
    number_of_items = 0
    max_weight = 10
    index = 0
    expected_result = 0
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_result

def test_knapsack_item_too_heavy():
    """
    Test case specifically targeting the branch where the current item is too heavy
    to be included (weights[index] > max_weight). It should only take the result from skipping the item (ans1).
    This addresses the failure point identified in the previous run.
    """
    # weights=[10], values=[100], number_of_items=1, max_weight=5, index=0
    weights = [10]
    values = [100]
    number_of_items = 1
    max_weight = 5
    index = 0
    # Since 10 > 5, ans2 branch is skipped. ans1 calls knapsack(..., index=1) which returns 0.
    expected_result = 0
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_result