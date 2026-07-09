import pytest
from source_module import combination_sum

def test_combination_sum_example_case():
    """
    Tests the combination_sum function with the example provided in the docstring.
    Candidates: [2, 3, 6, 7], Target: 7.
    Expected solutions: [[7], [2, 2, 3]]
    """
    candidates = [2, 3, 6, 7]
    target = 7
    expected = [[7], [2, 2, 3]]
    result = combination_sum(candidates, target)
    
    # Since the order of combinations might vary, we sort both lists of lists for comparison
    # and ensure the elements within each combination are sorted (which the implementation ensures
    # by starting the loop from 'index')
    assert sorted(result) == sorted(expected)

def test_combination_sum_basic_case():
    """
    Tests a simple case where a solution exists.
    Candidates: [2, 3, 5], Target: 8.
    Expected solution: [[2, 2, 2, 2], [2, 3, 3]]
    """
    candidates = [2, 3, 5]
    target = 8
    expected = [[2, 2, 2, 2], [2, 3, 3]]
    result = combination_sum(candidates, target)
    
    assert sorted(result) == sorted(expected)

def test_combination_sum_no_solution():
    """
    Tests a case where no combination sums up to the target.
    Candidates: [5, 10], Target: 3.
    Expected solution: []
    """
    candidates = [5, 10]
    target = 3
    expected = []
    result = combination_sum(candidates, target)
    assert result == expected

def test_combination_sum_target_is_candidate():
    """
    Tests a case where the target itself is present in the candidates.
    Candidates: [1, 2, 5], Target: 5.
    Expected solutions: [[5], [1, 1, 1, 1, 1], [1, 2, 2]] (Wait, [1, 1, 1, 1, 1] sums to 5. [1, 2, 2] sums to 5)
    Let's re-evaluate based on the logic:
    [5]
    [1, 1, 1, 1, 1]
    [1, 2, 2]
    """
    candidates = [1, 2, 5]
    target = 5
    expected = [[5], [1, 1, 1, 1, 1], [1, 2, 2]]
    result = combination_sum(candidates, target)
    
    # Sorting for comparison
    expected_sorted = [sorted(c) for c in expected]
    result_sorted = [sorted(c) for c in result]
    
    assert sorted(result_sorted) == sorted(expected_sorted)

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import combination_sum

def test_combination_sum_example_case():
    """
    Test case based on the docstring example: candidates [2, 3, 6, 7] and target 7.
    Expected solutions: [[7], [2, 2, 3]]
    """
    candidates = [2, 3, 6, 7]
    target = 7
    expected = [[7], [2, 2, 3]]
    result = combination_sum(candidates, target)
    # Sort results for stable comparison since order of combinations might vary
    result.sort()
    expected.sort()
    assert result == expected

def test_combination_sum_basic_case():
    """
    Test a basic case where multiple combinations exist, ensuring duplicates are handled correctly.
    Candidates [2, 3, 5], Target 8.
    Expected solutions: [[2, 2, 2, 2], [2, 3, 3]]
    """
    candidates = [2, 3, 5]
    target = 8
    expected = [[2, 2, 2, 2], [2, 3, 3]]
    result = combination_sum(candidates, target)
    result.sort()
    expected.sort()
    assert result == expected

def test_combination_sum_no_solution():
    """
    Test case where no combination of candidates sums up to the target.
    Candidates [10, 20], Target 5.
    """
    candidates = [10, 20]
    target = 5
    expected = []
    result = combination_sum(candidates, target)
    assert result == expected

def test_combination_sum_target_is_candidate():
    """
    Test case where the target itself is present in the candidates list.
    Candidates [1, 2, 3], Target 3.
    Expected solutions: [[3], [1, 1, 1], [1, 2]]
    """
    candidates = [1, 2, 3]
    target = 3
    expected = [[3], [1, 1, 1], [1, 2]]
    result = combination_sum(candidates, target)
    result.sort()
    expected.sort()
    assert result == expected

def test_combination_sum_with_duplicates_in_candidates():
    """
    Test case where the input candidates list contains duplicates, although the problem statement
    implies C is without duplicates. We test robustness by seeing how the internal sort handles it,
    though the DFS structure should handle unique combinations based on indices.
    Candidates [1, 1, 2], Target 3. (The implementation sorts first, so it becomes [1, 1, 2])
    Expected solutions: [[1, 1, 1], [1, 2]]
    """
    candidates = [1, 1, 2]
    target = 3
    # Since the implementation sorts candidates first, it uses the sorted list [1, 1, 2].
    # The DFS logic, by starting the next call at 'i', correctly handles using the second '1'
    # as a distinct path from the first '1' if needed, but the requirement is unique combinations.
    # The standard combination sum problem usually implies unique elements in the input set C.
    # Given the implementation sorts and then uses indices, it should find:
    # [1, 1, 1] (using the first 1, then the second 1, then the first 1 again if index allows, or similar path)
    # [1, 2]
    expected = [[1, 1, 1], [1, 2]]
    result = combination_sum(candidates, target)
    result.sort()
    expected.sort()
    assert result == expected

def test_combination_sum_large_target_and_small_candidates():
    """
    Test an edge case with a large target and small candidates, ensuring deep recursion works.
    Candidates [1], Target 10.
    Expected solution: [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]] (10 ones)
    """
    candidates = [1]
    target = 10
    expected = [[1] * 10]
    result = combination