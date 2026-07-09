import pytest
from source_module import find_previous_power_of_two

def test_find_previous_power_of_two_from_doctest():
    """
    Tests the function against the known sequence provided in the doctest.
    """
    expected_results = [0, 1, 2, 2, 4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]
    for i in range(18):
        assert find_previous_power_of_two(i) == expected_results[i]

def test_find_previous_power_of_two_zero_edge_case():
    """
    Tests the behavior when the input is 0, which should return 0.
    """
    assert find_previous_power_of_two(0) == 0

def test_find_previous_power_of_two_powers_of_two():
    """
    Tests inputs that are exact powers of two.
    """
    assert find_previous_power_of_two(1) == 1
    assert find_previous_power_of_two(2) == 2
    assert find_previous_power_of_two(4) == 4
    assert find_previous_power_of_two(8) == 8
    assert find_previous_power_of_two(16) == 16

def test_find_previous_power_of_two_non_powers_of_two():
    """
    Tests inputs that are not powers of two, checking the floor behavior.
    """
    # Test cases derived from the doctest sequence:
    assert find_previous_power_of_two(3) == 2
    assert find_previous_power_of_two(5) == 4
    assert find_previous_power_of_two(7) == 4
    assert find_previous_power_of_two(10) == 8
    assert find_previous_power_of_two(15) == 8
    assert find_previous_power_of_two(17) == 16

def test_find_previous_power_of_two_negative_input():
    """
    Tests that a negative integer input raises a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        find_previous_power_of_two(-5)
    assert "Input must be a non-negative integer" in str(excinfo.value)

def test_find_previous_power_of_two_float_input():
    """
    Tests that a float input raises a ValueError as per the doctest.
    """
    with pytest.raises(ValueError) as excinfo:
        find_previous_power_of_two(10.5)
    assert "Input must be a non-negative integer" in str(excinfo.value)

def test_find_previous_power_of_two_non_integer_input():
    """
    Tests that non-integer inputs (like strings) raise a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        find_previous_power_of_two("abc")
    assert "Input must be a non-negative integer" in str(excinfo.value)