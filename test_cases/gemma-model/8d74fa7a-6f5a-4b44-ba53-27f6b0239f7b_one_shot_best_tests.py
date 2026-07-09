from itertools import combinations
from collections import Counter
import pytest
from source_module import load_data, prune, apriori

def test_load_data_returns_correct_sample():
    """Tests that load_data returns the predefined sample transaction dataset."""
    expected = [['milk'], ['milk', 'butter'], ['milk', 'bread'], ['milk', 'bread', 'chips']]
    assert load_data() == expected

def test_prune_returns_candidates_when_all_subsets_are_present():
    """Tests prune when all subsets of candidates are present in the itemset counter."""
    itemset = ['X', 'Y', 'Z']
    candidates = [['X', 'Y'], ['X', 'Z'], ['Y', 'Z']]
    expected = [['X', 'Y'], ['X', 'Z'], ['Y', 'Z']]
    result = prune(itemset, candidates, 2)
    assert result == expected

def test_prune_returns_empty_when_candidate_is_not_subsequence():
    """Tests prune when a candidate is not a valid subsequence based on itemset frequency."""
    itemset = ['1', '2', '3', '4']
    candidates = ['1', '2', '4']
    # Based on documentation: prune(itemset, candidates, 3) -> []
    expected = []
    result = prune(itemset, candidates, 3)
    assert result == expected

def test_prune_with_different_length():
    """Tests prune with different length parameters."""
    # Test case derived from documentation: itemset = ['1', '2', '3', '4'], candidates = ['1', '2', '4'], length = 3
    itemset = ['1', '2', '3', '4']
    candidates = ['1', '2', '4']
    expected = []
    result = prune(itemset, candidates, 3)
    assert result == expected

def test_prune_with_length_one_candidate():
    """Tests prune behavior when length is 1 (though combinations logic might handle this edge case)."""
    # itemset_counter for ['A', 'B'] (length=2)
    itemset = ['A', 'B']
    # Candidate is ['A'] (length=1). The check inside prune looks for length-1 subsets.
    # If length=1, length-1=0. The logic checks if all 0 subsets are present. This should pass if candidates are single items.
    candidates = [['A'], ['B']]
    # itemset_counter for ['A', 'B'] means 'A' count >= 1, 'B' count >= 1.
    expected = [['A'], ['B']]
    result = prune(itemset, candidates, 1)
    assert result == expected

def test_apriori_with_known_data_and_min_support_2():
    """Tests apriori with the first documented example data and min_support=2."""
    data = [['A', 'B', 'C'], ['A', 'B'], ['A', 'C'], ['A', 'D'], ['B', 'C']]
    # Expected: [(['A', 'B'], 1), (['A', 'C'], 2), (['B', 'C'], 2)]
    expected = [(['A', 'B'], 1), (['A', 'C'], 2), (['B', 'C'], 2)]
    result = apriori(data, 2)
    
    # Note: The order of itemsets might depend on internal sorting/iteration, 
    # but we check for set equality of the resulting list of tuples.
    assert len(result) == len(expected)
    
    # Since the internal implementation sorts the itemsets, we compare sorted versions for robustness
    sorted_result = sorted([tuple(sorted(itemset)) for itemset, count in result])
    sorted_expected = sorted([tuple(sorted(itemset)) for itemset, count in expected])
    assert sorted_result == sorted_expected

def test_apriori_with_known_data_and_min_support_3():
    """Tests apriori with the second documented example data and min_support=3."""
    data = [['1', '2', '3'], ['1', '2'], ['1', '3'], ['1', '4'], ['2', '3']]
    # Expected: []
    expected = []
    result = apriori(data, 3)