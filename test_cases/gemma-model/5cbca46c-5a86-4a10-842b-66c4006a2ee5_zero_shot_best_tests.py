import pytest
from source_module import group_anagrams

def test_group_anagrams_example_case():
    """Test the provided example case for grouping anagrams."""
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    expected = [
        ["ate", "eat", "tea"],
        ["nat", "tan"],
        ["bat"]
    ]
    result = group_anagrams(strs)
    
    # Since the order of groups and elements within groups might vary based on dictionary iteration,
    # we need to check if the sets of anagrams match.
    # However, the implementation builds the result list sequentially based on when a new key is first seen.
    # We will sort the inner lists and the outer list of lists for robust comparison if order is not strictly guaranteed.
    
    # Let's rely on the structure implied by the implementation: the order of groups corresponds to the order of first appearance of the sorted string.
    
    # To make comparison robust against internal ordering within groups, we sort the inner lists.
    sorted_result = [sorted(group) for group in result]
    sorted_expected = [sorted(group) for group in expected]
    
    assert sorted_result == sorted_expected

def test_group_anagrams_empty_list():
    """Test the function with an empty list of strings."""
    strs = []
    expected = []
    result = group_anagrams(strs)
    assert result == expected

def test_group_anagrams_no_anagrams():
    """Test a list where no strings are anagrams of each other."""
    strs = ["a", "b", "c", "d"]
    # Each string sorts to itself, so each forms its own group.
    expected = [
        ["a"],
        ["b"],
        ["c"],
        ["d"]
    ]
    result = group_anagrams(strs)
    
    sorted_result = [sorted(group) for group in result]
    sorted_expected = [sorted(group) for group in expected]
    
    assert sorted_result == sorted_expected

def test_group_anagrams_single_string():
    """Test the function with a list containing only one string."""
    strs = ["hello"]
    expected = [
        ["hello"]
    ]
    result = group_anagrams(strs)
    assert result == expected

def test_group_anagrams_all_anagrams():
    """Test a list where all strings are anagrams of each other."""
    strs = ["abc", "bca", "cab"]
    expected = [
        ["abc", "bca", "cab"]
    ]
    result = group_anagrams(strs)
    
    sorted_result = [sorted(group) for group in result]
    sorted_expected = [sorted(group) for group in expected]
    
    assert sorted_result == sorted_expected

def test_group_anagrams_mixed_lengths_and_cases():
    """Test a case with mixed lengths and different characters."""
    strs = ["a", "aa", "b", "ab", "ba"]
    expected = [
        ["a", "aa"],  # 'a' sorts to 'a', 'aa' sorts to 'aa'
        ["b"],
        ["ab", "ba"]  # 'ab' and 'ba' both sort to 'ab'
    ]
    result = group_anagrams(strs)
    
    sorted_result = [sorted(group) for group in result]
    sorted_expected = [sorted(group) for group in expected]
    
    assert sorted_result == sorted_expected

def test_group_anagrams_case_sensitivity():
    """Test that the function is case-sensitive (as sorting is case-sensitive)."""
    strs = ["Eat", "tea", "ate"]
    # 'Eat' sorts to 'Aet'. 'tea' sorts to 'aet'. 'ate' sorts to 'aet'.
    # Assuming standard string sorting (ASCII order), 'E' < 'a'.
    # 'Eat' -> "Aet" (if case sensitive)
    # 'tea' -> "aet"
    # 'ate' -> "aet"
    
    # Let's trace:
    # "Eat" -> sorted("Eat") -> ['E', 'a', 't'] -> "Eat" (if Python sorts based on ASCII)
    # In Python, 'E'