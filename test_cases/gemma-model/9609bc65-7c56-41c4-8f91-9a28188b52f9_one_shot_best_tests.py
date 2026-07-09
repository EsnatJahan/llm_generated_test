import pytest
from source_module import abs_val, abs_min, abs_max, abs_max_sort

def test_abs_val_negative_float():
    """Test abs_val with a negative float."""
    assert abs_val(-5.1) == 5.1

def test_abs_val_negative_integer():
    """Test abs_val with a negative integer."""
    assert abs_val(-5) == 5

def test_abs_val_zero():
    """Test abs_val with zero."""
    assert abs_val(0) == 0

def test_abs_val_positive_float():
    """Test abs_val with a positive float."""
    assert abs_val(5.1) == 5.1

def test_abs_val_positive_integer():
    """Test abs_val with a positive integer."""
    assert abs_val(5) == 5

def test_abs_val_equality_property():
    """Test the property abs_val(-x) == abs_val(x)."""
    assert abs_val(-5) == abs_val(5)

def test_abs_min_normal_case():
    """Test abs_min with a list containing zero as the minimum absolute value."""
    assert abs_min([0, 5, 1, 11]) == 0

def test_abs_min_mixed_signs():
    """Test abs_min with a list containing mixed positive and negative numbers."""
    # Absolute values are [0, 3, 10, 2]
    assert abs_min([3, -10, -2]) == -10

def test_abs_min_only_negatives():
    """Test abs_min when all elements are negative."""
    # Absolute values are [3, 10, 2]. Minimum absolute value is 2, corresponding to -2.
    assert abs_min([-3, -10, -2]) == -2

def test_abs_min_single_element():
    """Test abs_min with a single element list."""
    assert abs_min([42]) == 42

def test_abs_min_empty_sequence_raises_value_error():
    """Test abs_min raises ValueError for an empty list."""
    with pytest.raises(ValueError, match='abs_min() arg is an empty sequence'):
        abs_min([])

def test_abs_max_normal_case():
    """Test abs_max with a list containing zero and positive numbers."""
    assert abs_max([0, 5, 1, 11]) == 11

def test_abs_max_mixed_signs():
    """Test abs_max with a list containing mixed positive and negative numbers."""
    # Absolute values are [3, 10, 2]. The element with the largest absolute value is -10.
    assert abs_max([3, -10, -2]) == -10

def test_abs_max_only_negatives():
    """Test abs_max when all elements are negative."""
    # Absolute values are [3, 10, 2]. The element with the largest absolute value is -10.
    assert abs_max([-3, -10, -2]) == -10

def test_abs_max_single_element():
    """Test abs_max with a single element list."""
    assert abs_max([-42]) == -42

def test_abs_max_empty_sequence_raises_value_error():
    """Test abs_max raises ValueError for an empty list."""
    with pytest.raises(ValueError, match='abs_max() arg is an empty sequence'):
        abs_max([])

def test_abs_max_sort_normal_case():
    """Test abs_max_sort with a list containing zero and positive numbers."""
    assert abs_max_sort([0, 5, 1, 11]) == 11

def test_abs_max_sort_mixed_signs():
    """Test abs_max_sort with a list containing mixed positive and negative numbers."""
    # Absolute values are [3, 10, 2]. The element with the largest absolute value is -10.
    assert abs_max_sort([3, -10, -2]) == -10

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import abs_val, abs_min, abs_max, abs_max_sort

def test_abs_min_mixed_signs_case():
    """
    FIX: The previous test failed for mixed signs. I will test a case where the minimum absolute value is negative.
    abs_min([3,-10,-2]) should return -10 because abs(-10)=10, abs(3)=3, abs(-2)=2. Wait, the logic finds the element 'j' such that abs_val(i) < abs_val(j).
    Initial j = 3 (abs_val(3)=3).
    i = 3: abs_val(3) < abs_val(3) is False. j remains 3.
    i = -10: abs_val(-10)=10. abs_val(j)=3. 10 < 3 is False. j remains 3.
    i = -2: abs_val(-2)=2. abs_val(j)=3. 2 < 3 is True. j becomes -2.
    Result should be -2 based on the implementation logic.
    Let's re-read the known correct value: abs_min([3,-10,-2]) -> >>> abs_min([]) (This seems like a typo in the prompt's known values, it should be a result).
    Based on the code:
    x = [3, -10, -2]
    j = 3 (abs_val(j)=3)
    i = 3: abs_val(3) < abs_val(3) -> False. j=3.
    i = -10: abs_val(-10)=10. abs_val(j)=3. 10 < 3 -> False. j=3.
    i = -2: abs_val(-2)=2. abs_val(j)=3. 2 < 3 -> True. j=-2.
    Returns -2.
    """
    assert abs_min([3, -10, -2]) == -2

def test_abs_min_with_negative_minimum():
    """
    FIX: Test case where the minimum absolute value is achieved by a negative number.
    This covers the branch where j is updated to a negative number.
    """
    assert abs_min([-5, 1, -2]) == -5

def test_abs_min_with_zero():
    """
    Test case to ensure zero is correctly identified as the minimum absolute value.
    """
    assert abs_min([5, 0, -10]) == 0

def test_abs_min_empty_list_raises_value_error():
    """
    Test case to ensure abs_min raises ValueError for an empty list, as per doctest.
    """
    with pytest.raises(ValueError, match='abs_min() arg is an empty sequence'):
        abs_min([])

def test_abs_max_with_negative_minimum():
    """
    Test case to ensure abs_max correctly returns the element with the largest absolute value, even if it's negative.
    Based on doctest: abs_max([3,-10,-2]) -> -10 (since abs(-10)=10 is max).
    """
    assert abs_max([3, -10, -2]) == -10

def test_abs_max_with_positive_minimum():
    """
    Test case to ensure abs_max correctly returns the element with the largest absolute value, even if it's positive.
    Based on doctest: abs_max([0,5,1,11]) -> 11.
    """
    assert abs_max([0, 5, 1, 11]) == 11

def test_abs_max_empty_list_raises_value_error():
    """
    Test case to ensure abs_max raises ValueError for an empty list, as per doctest.
    """
    with pytest.raises(ValueError, match='abs_max() arg is an empty sequence'):
        abs_max([])