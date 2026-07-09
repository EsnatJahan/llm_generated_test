import pytest
from source_module import is_happy_number

def test_is_happy_number_known_true_cases():
    """Tests known happy numbers based on doctests."""
    assert is_happy_number(19) is True
    assert is_happy_number(23) is True
    assert is_happy_number(1) is True

def test_is_happy_number_known_false_cases():
    """Tests known unhappy numbers based on doctests."""
    assert is_happy_number(2) is False

def test_is_happy_number_edge_case_one():
    """Tests the base case where the number is 1."""
    assert is_happy_number(1) is True

def test_is_happy_number_non_happy_sequence():
    """Tests a number that enters a cycle that does not include 1 (e.g., 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4)."""
    # 4 is an unhappy number
    assert is_happy_number(4) is False

def test_is_happy_number_large_happy_number():
    """Tests a larger number known to be happy (e.g., 7)."""
    # 7 -> 49 -> 16+81=97 -> 81+49=130 -> 1+9+0=10 -> 1+0=1
    assert is_happy_number(7) is True

def test_is_happy_number_large_unhappy_number():
    """Tests a larger number known to be unhappy (e.g., 12)."""
    # 12 -> 1+4=5 -> 25 -> 4+25=29 -> 4+81=85 -> 64+25=89 -> 64+81=145 -> 1+16+25=42 -> 16+4=20 -> 4+0=4 (cycle)
    assert is_happy_number(12) is False

def test_is_happy_number_zero_raises_value_error():
    """Tests that passing 0 raises a ValueError as per doctest."""
    with pytest.raises(ValueError) as excinfo:
        is_happy_number(0)
    assert "number=0 must be a positive integer" in str(excinfo.value)

def test_is_happy_number_negative_raises_value_error():
    """Tests that passing a negative number raises a ValueError as per doctest."""
    with pytest.raises(ValueError) as excinfo:
        is_happy_number(-19)
    assert "number=-19 must be a positive integer" in str(excinfo.value)

def test_is_happy_number_float_raises_value_error():
    """Tests that passing a float raises a ValueError as per doctest."""
    with pytest.raises(ValueError) as excinfo:
        is_happy_number(19.1)
    assert "number=19.1 must be a positive integer" in str(excinfo.value)

def test_is_happy_number_string_raises_value_error():
    """Tests that passing a string raises a ValueError as per doctest."""
    with pytest.raises(ValueError) as excinfo:
        is_happy_number("happy")
    assert "number='happy' must be a positive integer" in str(excinfo.value)