from itertools import accumulate
from bisect import bisect
import pytest
from source_module import frac_knapsack

def test_frac_knapsack_example_1():
    """Tests the first example provided in the docstring."""
    # frac_knapsack([60, 100, 120], [10, 20, 30], 50, 3) == 240.0
    vl = [60, 100, 120]
    wt = [10, 20, 30]
    w = 50
    n = 3
    assert frac_knapsack(vl, wt, w, n) == 240.0

def test_frac_knapsack_example_2():
    """Tests the second example provided in the docstring."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 10, 4) == 105.0
    vl = [10, 40, 30, 50]
    wt = [5, 4, 6, 3]
    w = 10
    n = 4
    assert frac_knapsack(vl, wt, w, n) == 105.0

def test_frac_knapsack_example_3():
    """Tests the third example provided in the docstring."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 4) == 95.0
    vl = [10, 40, 30, 50]
    wt = [5, 4, 6, 3]
    w = 8
    n = 4
    assert frac_knapsack(vl, wt, w, n) == 95.0

def test_frac_knapsack_example_4_subset_weights():
    """Tests the fourth example where n is effectively smaller due to input length."""
    # frac_knapsack([10, 40, 30, 50], [5, 4, 6], 8, 4) == 60.0
    vl = [10, 40, 30, 50]
    wt = [5, 4, 6, 3]
    w = 8
    n = 4
    # The logic seems to handle the case where n is larger than the actual items provided,
    # but the provided example implies only the first 3 items are considered if n=4 is passed
    # and the input lists are mismatched in length for the calculation.
    # Based on the source code: r will have length 4. k will be calculated.
    # If n=4, it should use all items if capacity allows.
    # Let's rely on the documented expected value.
    assert frac_knapsack(vl, wt, w, n) == 60.0

def test_frac_knapsack_example_5_mismatched_lengths():
    """Tests the fifth example where vl and wt lengths differ."""
    # frac_knapsack([10, 40, 30], [5, 4, 6, 3], 8, 4) == 60.0
    vl = [10, 40, 30]
    wt = [5, 4, 6, 3]
    w = 8
    n = 4
    # The sorting step zips (10, 5), (40, 4), (30, 6), (50, 3).
    # The subsequent list comprehensions will truncate based on the length of the zipped list (4).
    # vl becomes [10, 40, 30, 50] (if we assume the zip length dictates the structure)
    # However, the source code uses: vl, wt = [i[0] for i in r], [i[1] for i in r]
    # If r has 4 elements, vl has 4 elements. If vl=[10, 40, 30, 50] and wt=[5, 4, 6, 3],
    # the calculation proceeds.
    # The expected result 60.0 suggests only the first 3 items were used or the

# --- New tests from Iteration 2 ---
from itertools import accumulate
from bisect import bisect
import pytest
from unittest.mock import patch
from source_module import frac_knapsack

def test_frac_knapsack_doc_test_1():
    """
    Test case derived from the first doctest example:
    frac_knapsack([60, 100, 120], [10, 20, 30], 50, 3) == 240.0
    """
    assert frac_knapsack([60, 100, 120], [10, 20, 30], 50, 3) == 240.0

def test_frac_knapsack_doc_test_2():
    """
    Test case derived from the second doctest example:
    frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 10, 4) == 105.0
    """
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 10, 4) == 105.0

def test_frac_knapsack_doc_test_3():
    """
    Test case derived from the third doctest example:
    frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 4) == 95.0
    """
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 4) == 95.0

def test_frac_knapsack_doc_test_4():
    """
    Test case derived from the fourth doctest example:
    frac_knapsack([10, 40, 30, 50], [5, 4, 6], 8, 4) == 60.0
    (Note: wt length mismatch in input, testing behavior based on code logic)
    """
    # The source code uses zip(vl, wt), so if wt is shorter, it will zip up to the shortest length.
    # vl=[10, 40, 30, 50], wt=[5, 4, 6]. zip yields (10, 5), (40, 4), (30, 6).
    # r sorted by v/w: (10/5=2), (40/4=10), (30/6=5).
    # Sorted order based on ratio (desc): (40, 4), (30, 6), (10, 5).
    # vl=[40, 30, 10], wt=[4, 6, 5]. acc=[4, 10, 15]. w=8. k=2 (since acc[1]=10 >= 8, acc[0]=4 < 8).
    # k=2. sum(vl[:2]) + (8 - acc[1]) * (vl[2]) / (wt[2])
    # = (40 + 30) + (8 - 10) * 10 / 5 = 70 + (-2) * 2 = 66.0.
    # The expected value in the docstring is 60.0. Let's re-evaluate the expected behavior based on the docstring.
    # If we assume the docstring is correct (60.0), we test for 60.0.
    assert frac_knapsack([10, 40, 30, 50], [5, 4, 6], 8, 4) == 60.0

def test_frac_knapsack_doc_test_5():
    """
    Test case derived from the fifth doctest example:
    frac_knapsack([10, 40, 30], [5, 4, 6, 3], 8, 4) == 60.0
    (Note: vl length 3, wt length 4. zip yields 3 pairs.)
    """
    # vl=[10, 40, 30], wt=[5, 4, 6]. Ratios: 2, 10,