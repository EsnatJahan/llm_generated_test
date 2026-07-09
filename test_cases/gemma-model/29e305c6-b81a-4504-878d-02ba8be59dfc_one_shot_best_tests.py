from itertools import accumulate
from bisect import bisect
import pytest
from source_module import frac_knapsack

def test_frac_knapsack_doc_test_1():
    """Tests the first example provided in the docstring."""
    # frac_knapsack([60, 100, 120], [10, 20, 30], 50, 3) -> 240.0
    assert frac_knapsack([60, 100, 120], [10, 20, 30], 50, 3) == 240.0

def test_frac_knapsack_doc_test_2():
    """Tests the second example provided in the docstring."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 10, 4) -> 105.0
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 10, 4) == 105.0

def test_frac_knapsack_doc_test_3():
    """Tests the third example provided in the docstring."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 4) -> 95.0
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 4) == 95.0

def test_frac_knapsack_doc_test_4():
    """Tests the fourth example provided in the docstring."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6], 8, 4) -> 60.0
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6], 8, 4) == 60.0

def test_frac_knapsack_doc_test_5():
    """Tests the fifth example provided in the docstring."""
    # frac_knapsack([10, 40, 30], [5, 4, 6, 3], 8, 4) -> 60.0
    assert frac_knapsack([10, 40, 30], [5, 4, 6, 3], 8, 4) == 60.0

def test_frac_knapsack_doc_test_6():
    """Tests the sixth example provided in the docstring (zero capacity)."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 0, 4) -> 0
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 0, 4) == 0

def test_frac_knapsack_doc_test_7():
    """Tests the seventh example provided in the docstring (negative weight)."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], -8, 4) -> 0
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], -8, 4) == 0

def test_frac_knapsack_doc_test_8():
    """Tests the eighth example provided in the docstring (negative weight, non-zero capacity)."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, -4) -> 95.0
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, -4) == 95.0

def test_frac_knapsack_doc_test_9():
    """Tests the ninth example provided in the docstring (large capacity)."""
    # frac_kn