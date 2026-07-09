import pytest
from source_module import trimmean

def test_trimmean_normal_case():
    """Test trimmean with a typical array and a moderate percentage to neglect."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # per = 20 means neglect 10% from the bottom and 10% from the top.
    # ratio = 20/200 = 0.1
    # neg_val = int(10 * 0.1) = 1
    # arr.sort() -> [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # arr = arr[1:10-1] = arr[1:9] -> [2, 3, 4, 5, 6, 7, 8, 9] (Length 8)
    # Sum = 2+3+4+5+6+7+8+9 = 44
    # Mean = 44 / 8 = 5.5
    expected_mean = 5.5
    assert trimmean(arr.copy(), 20) == pytest.approx(expected_mean)

def test_trimmean_even_length_and_neglect():
    """Test trimmean where the resulting array length is even."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8]
    # per = 40 means neglect 20% from bottom and 20% from top.
    # ratio = 40/200 = 0.2
    # neg_val = int(8 * 0.2) = 1
    # arr.sort() -> [1, 2, 3, 4, 5, 6, 7, 8]
    # arr = arr[1:8-1] = arr[1:7] -> [2, 3, 4, 5, 6, 7] (Length 6)
    # Sum = 2+3+4+5+6+7 = 27
    # Mean = 27 / 6 = 4.5
    expected_mean = 4.5
    assert trimmean(arr.copy(), 40) == pytest.approx(expected_mean)

def test_trimmean_neglect_all_elements():
    """Test trimmean where the calculated trim_val results in an empty array."""
    arr = [1, 2, 3, 4]
    # per = 100 means neglect 50% from bottom and 50% from top.
    # ratio = 100/200 = 0.5
    # neg_val = int(4 * 0.5) = 2
    # arr.sort() -> [1, 2, 3, 4]
    # arr = arr[2:4-2] = arr[2:2] -> [] (Empty list)
    # The function will attempt division by zero if arr is empty.
    # Based on the implementation: arr = arr[neg_val:len(arr)-neg_val]
    # If neg_val = 2, len(arr) - neg_val = 4 - 2 = 2. Slice is arr[2:2] which is [].
    # The loop over arr will not run, cal_sum remains 0.
    # return cal_sum / len(arr) -> 0 / 0, which raises ZeroDivisionError.
    with pytest.raises(ZeroDivisionError):
        trimmean(arr.copy(), 100)

def test_trimmean_neglect_zero_elements():
    """Test trimmean where the calculated trim_val results in an empty array (boundary check)."""
    arr = [10, 20, 30, 40]
    # per = 100
    # ratio = 0.5
    # neg_val = int(4 * 0.5) = 2
    # arr = arr[2:4-2] = arr[2:2] -> []
    with pytest.raises(ZeroDivisionError):
        trimmean(arr.copy(), 100)