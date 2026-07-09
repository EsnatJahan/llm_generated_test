import pytest
from source_module import trimmean

def test_trimmean_normal_case():
    """Test trimmean with a typical array and percentage."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # per = 20 means neglect 10% from the best and 10% from the worst.
    # ratio = 20/200 = 0.1
    # neg_val = int(10 * 0.1) = int(1) = 1
    # Sorted arr: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # Trimmed array: arr[1:10-1] = arr[1:9] = [2, 3, 4, 5, 6, 7, 8, 9] (Length 8)
    # Sum = 2+3+4+5+6+7+8+9 = 44
    # Mean = 44 / 8 = 5.5
    per = 20
    expected_mean = 5.5
    assert trimmean(arr.copy(), per) == pytest.approx(expected_mean)

def test_trimmean_even_length_array():
    """Test trimmean with an array of even length."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8]
    # per = 20, ratio = 0.1
    # neg_val = int(8 * 0.1) = int(0.8) = 0
    # Trimmed array: arr[0:8-0] = arr[0:8] = [1, 2, 3, 4, 5, 6, 7, 8] (Length 8)
    # Sum = 36
    # Mean = 36 / 8 = 4.5
    per = 20
    expected_mean = 4.5
    assert trimmean(arr.copy(), per) == pytest.approx(expected_mean)

def test_trimmean_odd_length_array():
    """Test trimmean with an array of odd length."""
    arr = [1, 2, 3, 4, 5]
    # per = 20, ratio = 0.1
    # neg_val = int(5 * 0.1) = int(0.5) = 0
    # Trimmed array: arr[0:5-0] = arr[0:5] = [1, 2, 3, 4, 5] (Length 5)
    # Sum = 15
    # Mean = 15 / 5 = 3.0
    per = 20
    expected_mean = 3.0
    assert trimmean(arr.copy(), per) == pytest.approx(expected_mean)

def test_trimmean_large_percentage():
    """Test trimmean with a large percentage to neglect."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # per = 100 means neglect 50% from best and 50% from worst.
    # ratio = 100/200 = 0.5
    # neg_val = int(10 * 0.5) = int(5) = 5
    # Trimmed array: arr[5:10-5] = arr[5:5] = [] (Empty array)
    # The code will attempt division by zero if len(arr) becomes 0.
    # Let's trace: arr = arr[5:5] = []
    # The loop over arr will not run.
    # return cal_sum/len(arr) -> 0 / 0 -> ZeroDivisionError if not handled.
    # Based on the implementation: arr = arr[neg_val:len(arr)-neg_val]
    # If neg_val >= len(arr) - neg_val, the slice is empty.
    per = 100
    with pytest.raises(ZeroDivisionError):
        trimmean(arr.copy(), per)