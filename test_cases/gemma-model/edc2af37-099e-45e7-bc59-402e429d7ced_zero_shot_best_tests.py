import pytest
from source_module import knapsack

def test_knapsack_example_one_from_doctest():
    """Tests the first example provided in the docstring."""
    weights = [1, 2, 4, 5]
    values = [5, 4, 8, 6]
    number_of_items = 4
    max_weight = 5
    index = 0
    expected_profit = 13
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_profit

def test_knapsack_example_two_from_doctest():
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
    expected_profit = 0
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_profit

def test_knapsack_no_items_available():
    """Tests the case where number_of_items is 0."""
    weights = [1, 2, 3]
    values = [10, 20, 30]
    number_of_items = 0
    max_weight = 10
    index = 0
    expected_profit = 0
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_profit

def test_knapsack_item_too_heavy_for_capacity():
    """Tests a scenario where the current item's weight exceeds the remaining capacity."""
    # Item 0: weight 10, value 100
    # Item 1: weight 5, value 50
    weights = [10, 5]
    values = [100, 50]
    number_of_items = 2
    max_weight = 7
    index = 0
    # Since weight[0] (10) > max_weight (7), we only consider ans1 (skipping item 0)
    # ans1 = knapsack(..., index=1) -> knapsack([10, 5], [100, 50], 2, 7, 1)
    #   index=1: weight[1] (5) <= max_weight (7). ans2 = 50 + knapsack(..., max_weight=2, index=2)
    #     index=2: returns 0
    #   ans1 = 0
    #   ans2 = 50 + 0 = 50
    # Result should be max(0, 50) = 50
    expected_profit = 50
    assert knapsack(weights, values, number_of_items, max_weight, index) == expected_profit

def test_knapsack_item_fits_and_is_optimal():
    """Tests a scenario where taking the item leads to the optimal solution."""
    # Item 0: weight 2, value 10
    # Item 1: weight 3, value 12
    # Max weight 5
    weights = [2, 3]
    values = [10, 12]
    number_of_items = 2
    max_weight = 5
    index = 0
    # Option 1 (Skip item 0): knapsack(..., index=1) -> returns 12 (taking item 1)
    # Option 2 (Take item 0): 10 + knapsack(..., max_weight=3, index=1)
    #   knapsack(..., index=1): weight[1] (3) <= 3. ans2 = 12 + knapsack(..., max_weight=0