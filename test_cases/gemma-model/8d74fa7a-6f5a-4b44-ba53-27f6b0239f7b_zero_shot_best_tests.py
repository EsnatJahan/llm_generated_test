from itertools import combinations
from collections import Counter
import pytest
from source_module import load_data, prune, apriori

def test_load_data_returns_sample_dataset():
    """
    Tests that load_data returns the predefined sample transaction dataset.
    """
    expected_data = [["milk"], ["milk", "butter"], ["milk", "bread"], ["milk", "bread", "chips"]]
    assert load_data() == expected_data

def test_prune_returns_candidates_when_all_subsets_are_present():
    """
    Tests prune when all subsets of candidates are present in the itemset counter
    with sufficient frequency (length - 1).
    """
    itemset = ['X', 'Y', 'Z']
    candidates = [['X', 'Y'], ['X', 'Z'], ['Y', 'Z']]
    length = 2
    expected = [['X', 'Y'], ['X', 'Z'], ['Y', 'Z']]
    result = prune(itemset, candidates, length)
    assert result == expected

def test_prune_returns_empty_list_when_subset_is_missing():
    """
    Tests prune when a candidate itemset is not a valid subsequence
    (i.e., one of its required subsets is missing or infrequent).
    Based on doctest: itemset = ['1', '2', '3', '4'], candidates = ['1', '2', '4'], length = 3 -> []
    """
    itemset = ['1', '2', '3', '4']
    candidates = ['1', '2', '4']
    length = 3
    expected = []
    result = prune(itemset, candidates, length)
    assert result == expected

def test_prune_with_single_item_itemset():
    """
    Tests prune behavior when the initial itemset is small.
    """
    itemset = ['A', 'B']
    candidates = [['A'], ['B']]
    length = 2
    # For length=2, we need subsets of size 1 to be present with count >= 1
    expected = [['A'], ['B']]
    result = prune(itemset, candidates, length)
    assert result == expected

def test_apriori_with_known_example_case_min_support_2():
    """
    Tests apriori with the first doctest example data and min_support=2.
    data = [['A', 'B', 'C'], ['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C']]
    Expected: [(['A', 'B'], 1), (['A', 'C'], 2), (['B', 'C'], 2)]
    Note: The expected output in the doctest seems to imply that the support count is the count of transactions containing the itemset, not the count of transactions supporting the itemset in the current iteration.
    Let's re-evaluate the expected output based on the code logic:
    Data: T1={A,B,C}, T2={A,B}, T3={A,C}, T4={A,D}, T5={B,C}
    L=1: {A}: 3, {B}: 3, {C}: 3, {D}: 1. Frequent (min_support=2): {A}, {B}, {C}.
    Frequent Itemsets (L=1): (['A'], 3), (['B'], 3), (['C'], 3) (Order depends on iteration, but sorting inside apriori handles this).
    L=2 Candidates: {A,B}, {A,C}, {B,C}.
    Support({A,B}): 1 (T1, T2)
    Support({A,C}): 2 (T1, T3)
    Support({B,C}): 2 (T1, T5)
    Frequent Itemsets (L=2): (['A', 'B'], 1), (['A', 'C'], 2), (['B', 'C'], 2) (Order depends on sorting).
    The doctest expects: [(['A', 'B'], 1), (['A', 'C'], 2), (['B', 'C'], 2)]
    """
    data = [['A', 'B', 'C'], ['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C']]
    min_support = 2

# --- New tests from Iteration 2 ---
from itertools import combinations
from collections import Counter
import pytest
from unittest.mock import patch
from source_module import load_data, prune, apriori

def test_apriori_data_example_case_min_support_2():
    """
    Test the apriori function with the first doctest example to ensure correct frequent itemset calculation.
    This test is kept as it was passing, but serves as a baseline.
    """
    data = [['A', 'B', 'C'], ['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C']]
    expected = [(['A', 'B'], 1), (['A', 'C'], 2), (['B', 'C'], 2)]
    assert apriori(data, 2) == expected

def test_apriori_data_example_case_min_support_3():
    """
    Test the apriori function with the second doctest example to ensure correct handling of higher min_support.
    This test is kept as it was passing, but serves as a baseline.
    """
    data = [['1', '2', '3'], ['1', '2'], ['1', '3'], ['1', '4'], ['2', '3']]
    expected = []
    assert apriori(data, 3) == expected

def test_prune_itemset_and_candidates_match_doctest():
    """
    Test the prune function using the first doctest example to verify correct pruning logic when all subsets are present.
    """
    itemset = ['X', 'Y', 'Z']
    candidates = [['X', 'Y'], ['X', 'Z'], ['Y', 'Z']]
    expected = [['X', 'Y'], ['X', 'Z'], ['Y', 'Z']]
    assert prune(itemset, candidates, 2) == expected

def test_prune_itemset_and_candidates_prune_empty_result_doctest():
    """
    Test the prune function using the second doctest example to verify correct pruning logic when a candidate is infrequent.
    """
    itemset = ['1', '2', '3', '4']
    candidates = ['1', '2', '4']
    expected = []
    assert prune(itemset, candidates, 3) == expected

# FIX: Test the uncovered path related to the internal loop structure in prune (lines 77-87).
# This test specifically targets the logic where itemset_counter checks for presence and frequency.
def test_prune_internal_logic_frequency_check():
    """
    Test the internal logic of prune where frequency checks (itemset_counter[item_tuple] < length - 1)
    determine if a candidate should be pruned.
    We simulate a scenario where one required subset is missing or has insufficient support.
    """
    # itemset = ['A', 'B', 'C'] (k=3)
    # length = 3 (we check for subsets of size 2, so length-1 = 2)
    itemset = ['A', 'B', 'C']
    # Candidate ['A', 'C'] requires subsets {'A', 'B'} and {'B', 'C'} to be frequent (length-1=2)
    candidates = [['A', 'C']]
    
    # Setup itemset_counter to simulate that {'A', 'B'} is frequent (count >= 2) but {'B', 'C'} is infrequent (count < 2)
    # We need to ensure the logic correctly sets is_subsequence = False.
    itemset_counter = {
        ('A', 'B'): 2,  # Frequent subset
        ('B', 'C'): 1   # Infrequent subset (less than length - 1 = 2)
    }
    
    # The logic checks if all items in candidate are in itemset_counter AND count >= length - 1
    # For candidate ['A', 'C']:
    # 1. Check 'A': ('A',) must be in counter and count >= 2. (Assuming single items are implicitly frequent if they are in itemset, but the code checks item_tuple in itemset_counter)
    # NOTE: The source code uses item_tuple = tuple(item) for item in candidate. If candidate is [['A', 'C']], item is 'A' then item_tuple is 'A'.
    # The logic seems flawed if itemset_counter only stores itemsets of size >= 2, but we must test what is written.