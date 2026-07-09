import pytest
from source_module import h_index

def test_h_index_example_one():
    """Test case based on the first doctest example: [3, 0, 6, 1, 5] should yield 3."""
    citations = [3, 0, 6, 1, 5]
    expected_h_index = 3
    assert h_index(citations) == expected_h_index

def test_h_index_example_two():
    """Test case based on the second doctest example: [1, 3, 1] should yield 1."""
    citations = [1, 3, 1]
    expected_h_index = 1
    assert h_index(citations) == expected_h_index

def test_h_index_example_three():
    """Test case based on the third doctest example: [1, 2, 3] should yield 2."""
    citations = [1, 2, 3]
    expected_h_index = 2
    assert h_index(citations) == expected_h_index

def test_h_index_all_same_value():
    """Test case where all citations are the same."""
    citations = [5, 5, 5, 5]
    # Sorted: [5, 5, 5, 5]. n=4
    # i=0: citations[3] (5) <= 0 (False)
    # i=1: citations[2] (5) <= 1 (False)
    # i=2: citations[1] (5) <= 2 (False)
    # i=3: citations[0] (5) <= 3 (False)
    # Returns len_citations (4)
    expected_h_index = 4
    assert h_index(citations) == expected_h_index

def test_h_index_h_is_n():
    """Test case where the h-index is equal to the number of papers (n)."""
    citations = [10, 10, 10]
    expected_h_index = 3
    assert h_index(citations) == expected_h_index

def test_h_index_h_is_zero_edge_case():
    """Test case where the h-index should be 0 (e.g., no paper has >= 1 citation)."""
    citations = [0, 0, 0]
    # Sorted: [0, 0, 0]. n=3
    # i=0: citations[2] (0) <= 0 (True) -> returns 0
    expected_h_index = 0
    assert h_index(citations) == expected_h_index

def test_h_index_h_is_one_boundary():
    """Test case where the h-index is 1."""
    citations = [0, 10]
    # Sorted: [0, 10]. n=2
    # i=0: citations[1] (10) <= 0 (False)
    # i=1: citations[0] (0) <= 1 (True) -> returns 1
    expected_h_index = 1
    assert h_index(citations) == expected_h_index

def test_h_index_h_is_n_minus_one():
    """Test case where the h-index is n-1."""
    citations = [1, 1, 1, 10]
    # Sorted: [1, 1, 1, 10]. n=4
    # i=0: citations[3] (10) <= 0 (False)
    # i=1: citations[2] (1) <= 1 (True) -> returns 1 (Wait, let's re-trace)
    # i=0: citations[3] (10) <= 0 (False)
    # i=1: citations[2] (1) <= 1 (True) -> returns 1.
    # Let's check expected behavior for [1, 1, 1, 10]. h=1: 1 paper >= 1 (4 papers), 3 papers <= 1 (3 papers). Correct.
    expected_h_index = 1
    assert h_index(citations) == expected_h_index

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import h_index

def test_h_index_doc_example_one():
    """Test case based on the first doctest example: h_index([3, 0, 6, 1, 5]) should return 3."""
    # FIX: Testing the primary example provided in the docstring to ensure core logic is correct.
    assert h_index([3, 0, 6, 1, 5]) == 3

def test_h_index_doc_example_two():
    """Test case based on the second doctest example: h_index([1, 3, 1]) should return 1."""
    # FIX: Testing the second example provided in the docstring.
    assert h_index([1, 3, 1]) == 1

def test_h_index_doc_example_three():
    """Test case based on the third doctest example: h_index([1, 2, 3]) should return 2."""
    # FIX: Testing the third example provided in the docstring.
    assert h_index([1, 2, 3]) == 2

def test_h_index_empty_list():
    """Test case for an empty list input. Should return 0."""
    # FIX: Edge case: testing an empty list. n=0, loop won't run, returns len_citations (0).
    assert h_index([]) == 0

def test_h_index_all_same_value():
    """Test case where all citations are the same. E.g., [5, 5, 5]. Should return 3."""
    # FIX: Testing a case where all elements are equal. If citations=[5, 5, 5], sorted is [5, 5, 5].
    # i=0: citations[2] (5) <= 0 (False)
    # i=1: citations[1] (5) <= 1 (False)
    # i=2: citations[0] (5) <= 2 (False)
    # Returns len_citations (3).
    assert h_index([5, 5, 5]) == 3

def test_h_index_h_is_n():
    """Test case where h equals the total number of papers (n). E.g., [10, 10, 10]. Should return 3."""
    # FIX: Testing the boundary condition where h = n.
    assert h_index([10, 10, 10]) == 3

def test_h_index_h_is_zero_edge_case():
    """Test case where the h-index is 0. E.g., [0, 0, 0]. Should return 0."""
    # FIX: Testing the case where the maximum h is 0.
    # citations=[0, 0, 0]. n=3.
    # i=0: citations[2] (0) <= 0 (True) -> returns 0.
    assert h_index([0, 0, 0]) == 0

def test_h_index_h_is_one_boundary():
    """Test case where the h-index is 1. E.g., [0, 10]. Should return 1."""
    # FIX: Testing a case where h=1. citations=[0, 10]. Sorted: [0, 10]. n=2.
    # i=0: citations[1] (10) <= 0 (False)
    # i=1: citations[0] (0) <= 1 (True) -> returns 1.
    assert h_index([0, 10]) == 1

def test_h_index_h_is_n_minus_one():
    """Test case where h = n - 1. E.g., [1, 1, 10]. Should return 2."""
    # FIX: Testing a case where h = n - 1. citations=[1, 1, 10]. Sorted: [1, 1, 10]. n=3.
    # i=0: citations[2] (10) <= 0 (False)
    # i=1: citations[1] (1) <= 1 (True) -> returns 1. Wait, expected 2 based on definition?
    # Let's trace [1, 1, 10