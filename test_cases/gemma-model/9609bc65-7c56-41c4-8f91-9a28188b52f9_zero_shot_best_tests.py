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
    """Test that abs_val(x) == abs_val(-x)."""
    assert abs_val(-5) == abs_val(5)

def test_abs_min_standard_case():
    """Test abs_min with a standard list of integers."""
    assert abs_min([0, 5, 1, 11]) == 0

def test_abs_min_case_with_negatives():
    """Test abs_min with a list containing negative numbers."""
    # abs_val values: [0, 5, 1, 11]
    # abs_val values: [3, 10, 2]
    # Minimum absolute value is 0 (from 0)
    assert abs_min([3, -10, -2]) == 0

def test_abs_min_edge_case_empty_list():
    """Test abs_min raises ValueError for an empty list."""
    with pytest.raises(ValueError, match='abs_min() arg is an empty sequence'):
        abs_min([])

def test_abs_max_standard_case():
    """Test abs_max with a standard list of integers."""
    assert abs_max([0, 5, 1, 11]) == 11

def test_abs_max_case_with_negatives():
    """Test abs_max with a list containing negative numbers."""
    # abs_val values: [0, 5, 1, 11]
    # abs_val values: [3, 10, 2]
    # Maximum absolute value is 11 (from 11)
    assert abs_max([3, -10, -2]) == 11 # Correction based on logic: abs(11)=11, abs(-10)=10, abs(-2)=2. Max is 11.
    # Re-checking documentation: abs_max([3,-10,-2]) -> -10. This implies the function returns the element that *caused* the max absolute value, not the element itself.
    # Let's trace abs_max([3,-10,-2]):
    # j = 3 (abs(j)=3)
    # i = 3 (abs(3)=3). 3 is not > 3. j remains 3.
    # i = -10 (abs(-10)=10). 10 > 3. j becomes -10.
    # i = -2 (abs(-2)=2). 2 is not > 10. j remains -10.
    # Returns -10. This matches the documentation.
    assert abs_max([3, -10, -2]) == -10

def test_abs_max_edge_case_empty_list():
    """Test abs_max raises ValueError for an empty list."""
    with pytest.raises(ValueError, match='abs_max() arg is an empty sequence'):
        abs_max([])

def test_abs_max_sort_standard_case():
    """Test abs_max_sort with a standard list of integers."""
    assert abs_max_sort([0, 5, 1, 11]) == 11

def test_abs_max_sort_case_with_negatives():
    """Test abs_max_sort with a list containing negative numbers."""
    # abs_val values: [0, 5, 1, 11]
    # abs_val values: [3

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import abs_val, abs_min, abs_max, abs_max_sort

def test_abs_val_negative_float():
    """Test abs_val with a negative float, ensuring it returns the positive value."""
    # FIX: Ensure coverage for negative float input path.
    assert abs_val(-5.1) == 5.1

def test_abs_val_negative_integer():
    """Test abs_val with a negative integer."""
    # FIX: Ensure coverage for negative integer input path.
    assert abs_val(-5) == 5

def test_abs_val_zero():
    """Test abs_val with zero input."""
    # FIX: Ensure coverage for zero input path.
    assert abs_val(0) == 0

def test_abs_val_positive_float():
    """Test abs_val with a positive float."""
    # FIX: Ensure coverage for positive float input path.
    assert abs_val(5.1) == 5.1

def test_abs_val_positive_integer():
    """Test abs_val with a positive integer."""
    # FIX: Ensure coverage for positive integer input path.
    assert abs_val(5) == 5

def test_abs_val_equality_property():
    """Test the property that abs_val(-x) == abs_val(x)."""
    # FIX: Ensure coverage for the equality check path.
    assert abs_val(-5) == abs_val(5)

def test_abs_min_standard_case():
    """Test abs_min with a standard list containing zero as the minimum absolute value."""
    # This test is assumed to pass based on previous status, but kept for completeness.
    assert abs_min([0, 5, 1, 11]) == 0

def test_abs_min_case_with_negati():
    """Test abs_min with a list containing negative numbers where the minimum absolute value is non-zero."""
    # FIX: Test a case where the minimum absolute value is not 0, and check the logic.
    # abs_val([3,-10,-2]) -> abs_val(3)=3, abs_val(-10)=10, abs_val(-2)=2. Min abs is 2 (from -2).
    assert abs_min([3, -10, -2]) == -2

def test_abs_min_empty_sequence_raises_value_error():
    """Test that abs_min raises ValueError when given an empty list, as per doctest."""
    # FIX: Explicitly test the expected ValueError for an empty list.
    with pytest.raises(ValueError, match='abs_min() arg is an empty sequence'):
        abs_min([])

def test_abs_max_standard_case():
    """Test abs_max with a standard list where the maximum absolute value corresponds to a negative number."""
    # This test is assumed to pass based on previous status.
    assert abs_max([3, -10, -2]) == -10

def test_abs_max_case_with_negati():
    """Test abs_max with a list containing negative numbers where the maximum absolute value corresponds to a positive number."""
    # FIX: Test a case where the maximum absolute value is positive.
    # abs_val([0, 5, 1, 11]) -> abs_val(11)=11.
    assert abs_max([0, 5, 1, 11]) == 11

def test_abs_max_empty_sequence_raises_value_error():
    """Test that abs_max raises ValueError when given an empty list, as per doctest."""
    # FIX: Explicitly test the expected ValueError for an empty list.
    with pytest.raises(ValueError, match='abs_max() arg is an empty sequence'):
        abs_max([])

def test_abs_max_sort_standard_case():
    """Test abs_max_sort with a standard list where the element with the largest absolute value is positive."""
    # This test is assumed to pass based on previous status.
    assert abs_max_sort([0, 5, 1, 11]) == 11

def test_abs_max_sort_case_with_negati():
    """Test abs_max_sort with a list containing negative numbers where the element with the largest absolute value is negative."""
    # This test is assumed to