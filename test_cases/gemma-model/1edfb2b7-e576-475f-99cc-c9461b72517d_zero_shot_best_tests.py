import pytest
from source_module import is_arithmetic_series, arithmetic_mean

def test_is_arithmetic_series_true_cases():
    """Tests is_arithmetic_series with lists that are arithmetic series."""
    assert is_arithmetic_series([2, 4, 6]) is True
    assert is_arithmetic_series([1, 2, 3]) is True
    assert is_arithmetic_series([10, 10, 10]) is True  # Constant difference of 0

def test_is_arithmetic_series_false_cases():
    """Tests is_arithmetic_series with lists that are not arithmetic series."""
    assert is_arithmetic_series([3, 6, 12, 24]) is False
    assert is_arithmetic_series([1, 3, 6, 10]) is False

def test_is_arithmetic_series_single_element():
    """Tests is_arithmetic_series with a single-element list, which should be True."""
    assert is_arithmetic_series([5]) is True

def test_is_arithmetic_series_edge_case_empty_list():
    """Tests is_arithmetic_series with an empty list, expecting ValueError."""
    with pytest.raises(ValueError, match="Input list must be a non empty list"):
        is_arithmetic_series([])

def test_is_arithmetic_series_invalid_input_type():
    """Tests is_arithmetic_series with non-list input, expecting ValueError."""
    with pytest.raises(ValueError, match="Input series is not valid, valid series -"):
        is_arithmetic_series(4)
    with pytest.raises(ValueError, match="Input series is not valid, valid series -"):
        is_arithmetic_series("not a list")

def test_arithmetic_mean_normal_cases():
    """Tests arithmetic_mean with standard arithmetic series."""
    assert arithmetic_mean([2, 4, 6]) == 4.0
    assert arithmetic_mean([3, 6, 9, 12]) == 7.5

def test_arithmetic_mean_non_integer_result():
    """Tests arithmetic_mean resulting in a float."""
    # Expected: (4 + 8 + 1) / 3 = 13 / 3 = 4.333...
    expected = 4.333333333333333
    assert arithmetic_mean([4, 8, 1]) == pytest.approx(expected)

def test_arithmetic_mean_simple_series():
    """Tests arithmetic_mean for a simple series."""
    assert arithmetic_mean([1, 2, 3]) == 2.0

def test_arithmetic_mean_single_element():
    """Tests arithmetic_mean with a single element."""
    assert arithmetic_mean([10]) == 10.0

def test_arithmetic_mean_edge_case_empty_list():
    """Tests arithmetic_mean with an empty list, expecting ValueError."""
    with pytest.raises(ValueError, match="Input list must be a non empty list"):
        arithmetic_mean([])

def test_arithmetic_mean_invalid_input_type():
    """Tests arithmetic_mean with non-list input, expecting ValueError."""
    with pytest.raises(ValueError, match="Input series is not valid, valid series -"):
        arithmetic_mean(4)
    with pytest.raises(ValueError, match="Input series is not valid, valid series -"):
        arithmetic_mean("not a list")