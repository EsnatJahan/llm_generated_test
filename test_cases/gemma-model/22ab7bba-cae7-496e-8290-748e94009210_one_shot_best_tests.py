from __future__ import annotations
import pytest
from source_module import random_pivot, kth_number

def test_random_pivot_returns_element_in_list():
    """Test that random_pivot returns an element present in the input list."""
    data = [10, 20, 30, 40, 50]
    result = random_pivot(data)
    assert result in data

def test_kth_number_example_case_3rd_smallest():
    """Test kth_number with a standard list and k=3, expecting 3."""
    lst = [2, 1, 3, 4, 5]
    k = 3
    # Based on doctest: kth_number([2, 1, 3, 4, 5], 3) == 3
    assert kth_number(lst, k) == 3

def test_kth_number_example_case_1st_smallest():
    """Test kth_number with a standard list and k=1, expecting 1."""
    lst = [2, 1, 3, 4, 5]
    k = 1
    # Based on doctest: kth_number([2, 1, 3, 4, 5], 1) == 1
    assert kth_number(lst, k) == 1

def test_kth_number_example_case_largest():
    """Test kth_number with a standard list and k=length, expecting the maximum element."""
    lst = [2, 1, 3, 4, 5]
    k = 5
    # Based on doctest: kth_number([2, 1, 3, 4, 5], 5) == 5
    assert kth_number(lst, k) == 5

def test_kth_number_example_case_second_smallest():
    """Test kth_number with a different list and k=2, expecting 3."""
    lst = [3, 2, 5, 6, 7, 8]
    k = 2
    # Based on doctest: kth_number([3, 2, 5, 6, 7, 8], 2) == 3
    assert kth_number(lst, k) == 3

def test_kth_number_example_case_larger_list():
    """Test kth_number with a larger list and k=4, expecting 43."""
    lst = [25, 21, 98, 100, 76, 22, 43, 60, 89, 87]
    k = 4
    # Based on doctest: kth_number([25, 21, 98, 100, 76, 22, 43, 60, 89, 87], 4) == 43
    assert kth_number(lst, k) == 43

def test_kth_number_edge_case_k_equals_one():
    """Test kth_number when k=1, ensuring the minimum element is returned regardless of pivot."""
    lst = [5, 1, 9, 3]
    k = 1
    # The result must be the minimum element, which is 1.
    assert kth_number(lst, k) == 1

def test_kth_number_edge_case_k_equals_length():
    """Test kth_number when k equals the length of the list, ensuring the maximum element is returned."""
    lst = [5, 1, 9, 3]
    k = len(lst)
    # The result must be the maximum element, which is 9.
    assert kth_number(lst, k) == 9

def test_kth_number_edge_case_duplicates():
    """Test kth_number with duplicate elements."""
    lst = [5, 2, 5, 1, 5]
    k = 3
    # Sorted: [1, 2, 5, 5, 5]. The 3rd smallest is 5.
    assert kth_number(lst, k) == 5

def test_kth_number_edge_case_negative_numbers():
    """Test kth_number with negative numbers."""
    lst = [-5, -1, -10, -3]
    k

# --- New tests from Iteration 2 ---
from unittest.mock import call
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import kth_number, random_pivot

# FIX: Test the behavior when the pivot chosen by random_pivot is the kth element.
# Since random_pivot uses random.choice, we must mock it to ensure deterministic testing
# for this specific branch condition.
def test_kth_number_pivot_is_kth_element():
    """Test kth_number when the randomly chosen pivot is exactly the kth smallest element."""
    # Arrange: We need a list and a pivot that is the kth smallest.
    # Let lst = [1, 2, 3, 4, 5], k = 3. The 3rd smallest is 3.
    # We mock random_pivot to return 3.
    lst = [1, 2, 3, 4, 5]
    k = 3
    
    with patch('source_module.random_pivot', return_value=3) as mock_random_pivot:
        # Act
        result = kth_number(lst, k)
        
        # Assert
        assert result == 3
        mock_random_pivot.assert_called_once_with(lst)

# FIX: Test the branch where the pivot is in the 'big' partition (len(small) < k - 1).
# This requires ensuring the recursive call is correct: kth_number(big, k - len(small) - 1).
def test_kth_number_pivot_in_big_partition():
    """Test kth_number when the pivot falls into the 'big' partition, requiring recursion on 'big'."""
    # Arrange: lst = [1, 5, 10, 15, 20], k = 4.
    # If pivot = 10: small=[1, 5] (len=2). big=[15, 20] (len=2).
    # k=4. len(small)=2. k-1 = 3. Since 2 < 3, we enter the elif branch.
    # Expected recursive call: kth_number(big, 4 - 2 - 1) = kth_number([15, 20], 1)
    # The 1st smallest in [15, 20] is 15.
    lst = [1, 5, 10, 15, 20]
    k = 4
    
    with patch('source_module.random_pivot', return_value=10) as mock_random_pivot:
        # Act
        result = kth_number(lst, k)
        
        # Assert
        assert result == 15
        mock_random_pivot.assert_called_once_with(lst)

# FIX: Test the branch where the pivot is in the 'small' partition (len(small) >= k).
# This requires ensuring the recursive call is correct: kth_number(small, k).
def test_kth_number_pivot_in_small_partition():
    """Test kth_number when the pivot falls into the 'small' partition, requiring recursion on 'small'."""
    # Arrange: lst = [1, 2, 3, 4, 5], k = 2.
    # If pivot = 3: small=[1, 2] (len=2). big=[4, 5] (len=2).
    # k=2. len(small)=2. Since 2 >= k (2), we enter the else branch.
    # Expected recursive call: kth_number(small, 2) = kth_number([1, 2], 2)
    # The 2nd smallest in [1, 2] is 2.
    lst = [1, 2, 3, 4, 5]
    k = 2
    
    with patch('source_module.random_pivot', return_value=3) as mock_random_pivot:
        # Act
        result = kth_number(lst, k)
        
        # Assert
        assert result == 2
        mock_random_pivot.assert_called_once_with(lst)

# FIX: Test the exact doctest case for the largest element (k=n).
def test_kth_number_k_equals_n():
    """Test kth_number when k is equal to the length of the list (finding the maximum element)."""
    # Arrange: Based on doctest: