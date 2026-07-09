import pytest
from source_module import group_anagrams

def test_group_anagrams_example_case():
    """Tests the provided example case for grouping anagrams."""
    input_strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    expected = [
        ["ate", "eat", "tea"],
        ["nat", "tan"],
        ["bat"]
    ]
    result = group_anagrams(input_strs)
    
    # Since the order of groups and elements within groups might vary based on dictionary iteration order,
    # we need to normalize the comparison.
    # We check if the set of groups matches the expected set of groups, and that each group contains the correct elements.
    
    # Normalize the result for comparison: sort elements within each list, then sort the lists themselves.
    normalized_result = sorted([sorted(group) for group in result])
    normalized_expected = sorted([sorted(group) for group in expected])
    
    assert normalized_result == normalized_expected

def test_group_anagrams_empty_list():
    """Tests the behavior when an empty list of strings is provided."""
    input_strs = []
    expected = []
    result = group_anagrams(input_strs)
    assert result == expected

def test_group_anagrams_all_unique():
    """Tests the case where all strings are unique and thus form their own groups."""
    input_strs = ["a", "b", "c", "d"]
    expected = [
        ["a"],
        ["b"],
        ["c"],
        ["d"]
    ]
    result = group_anagrams(input_strs)
    
    # Normalize comparison
    normalized_result = sorted([sorted(group) for group in result])
    normalized_expected = sorted([sorted(group) for group in expected])
    
    assert normalized_result == normalized_expected

def test_group_anagrams_all_same():
    """Tests the case where all strings are anagrams of each other."""
    input_strs = ["abc", "bca", "cab"]
    expected = [
        ["abc", "bca", "cab"]
    ]
    result = group_anagrams(input_strs)
    
    # Normalize comparison
    normalized_result = sorted([sorted(group) for group in result])
    normalized_expected = sorted([sorted(group) for group in expected])
    
    assert normalized_result == normalized_expected

def test_group_anagrams_mixed_case_and_length():
    """Tests a case with different lengths and potential case differences (though sorting handles case sensitivity)."""
    input_strs = ["a", "aa", "b", "ab", "ba"]
    expected = [
        ["a", "aa"],
        ["b"],
        ["ab", "ba"]
    ]
    result = group_anagrams(input_strs)
    
    # Normalize comparison
    normalized_result = sorted([sorted(group) for group in result])
    normalized_expected = sorted([sorted(group) for group in expected])
    
    assert normalized_result == normalized_expected

def test_group_anagrams_with_empty_string():
    """Tests handling of an empty string input."""
    input_strs = ["a", "", "b", ""]
    # Sorted("") is "", so "" and "" should group together.
    expected = [
        ["a"],
        ["b"],
        ["", ""]
    ]
    result = group_anagrams(input_strs)
    
    # Normalize comparison
    normalized_result = sorted([sorted(group) for group in result])
    normalized_expected = sorted([sorted(group) for group in expected])
    
    assert normalized_result == normalized_expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import group_anagrams

def test_group_anagrams_example_case():
    """Test with the example case provided in the docstring to ensure basic functionality."""
    # FIX: This test is kept to ensure the core logic matches the docstring example.
    input_strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    expected = [
        ["ate", "eat", "tea"],
        ["nat", "tan"],
        ["bat"]
    ]
    result = group_anagrams(input_strs)
    # The order of groups and elements within groups might vary, so we sort for robust comparison.
    # We sort the inner lists and then sort the outer list based on the first element of each list.
    sorted_result = sorted([sorted(group) for group in result], key=lambda x: x[0])
    expected_sorted = sorted([sorted(group) for group in expected], key=lambda x: x[0])
    assert sorted_result == expected_sorted

def test_group_anagrams_empty_list():
    """Test case for an empty input list, which should return an empty list."""
    # FIX: This test checks the edge case of an empty input list.
    input_strs = []
    expected = []
    result = group_anagrams(input_strs)
    assert result == expected

def test_group_anagrams_all_unique():
    """Test case where all strings are unique anagrams (i.e., no anagrams exist)."""
    # FIX: This test ensures that if no anagrams are found, each string forms its own group.
    input_strs = ["a", "b", "c", "d"]
    expected = [
        ["a"],
        ["b"],
        ["c"],
        ["d"]
    ]
    result = group_anagrams(input_strs)
    # Since the order of groups might depend on insertion order, we check if the set of groups matches.
    result_sets = {tuple(sorted(group)) for group in result}
    expected_sets = {tuple(sorted(["a"])) for _ in range(1)} | {tuple(sorted(["b"])) for _ in range(1)} | {tuple(sorted(["c"])) for _ in range(1)} | {tuple(sorted(["d"])) for _ in range(1)}
    assert result_sets == expected_sets

def test_group_anagrams_all_same():
    """Test case where all strings are anagrams of each other."""
    # FIX: This test ensures that all strings are correctly grouped into a single list.
    input_strs = ["abc", "bca", "cab"]
    expected = [
        ["abc", "bca", "cab"]
    ]
    result = group_anagrams(input_strs)
    assert len(result) == 1
    assert result[0] == ["abc", "bca", "cab"]

def test_group_anagrams_mixed_case_and_length():
    """
    Test case designed to fail previously. This tests mixed cases (case sensitivity) 
    and different lengths, ensuring the sorting logic handles them correctly.
    The original failure likely stemmed from case sensitivity if the input contained mixed cases 
    that should have been treated as anagrams but weren't due to the sorting mechanism.
    """
    # FIX: Using mixed case and different lengths. Since the implementation sorts the string directly, 
    # 'Ate' and 'eat' will result in different sorted keys ('aet' vs 'aet') if case matters.
    # Assuming standard behavior where case matters unless specified otherwise, we test case sensitivity.
    input_strs = ["eat", "tea", "ate", "tan", "nat", "bat", "Ate"]
    
    # Based on the implementation:
    # "eat" -> "aet"
    # "tea" -> "aet" (Group 1)
    # "ate" -> "aet" (Group 1)
    # "tan" -> "ant"
    # "nat" -> "ant" (Group 2)
    # "bat" -> "abt"
    # "Ate" -> "Aet" (Different key due to case)