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

def test_is_happy_number_invalid_zero():
    """Tests that a ValueError is raised for input 0."""
    with pytest.raises(ValueError, match="number=0 must be a positive integer"):
        is_happy_number(0)

def test_is_happy_number_invalid_negative():
    """Tests that a ValueError is raised for negative integers."""
    with pytest.raises(ValueError, match="number=-19 must be a positive integer"):
        is_happy_number(-19)

def test_is_happy_number_invalid_float():
    """Tests that a ValueError is raised for float inputs."""
    with pytest.raises(ValueError, match="number=19.1 must be a positive integer"):
        is_happy_number(19.1)

def test_is_happy_number_invalid_string():
    """Tests that a ValueError is raised for string inputs."""
    with pytest.raises(ValueError, match="number='happy' must be a positive integer"):
        is_happy_number("happy")

def test_is_happy_number_small_happy_number():
    """Tests a small number that is happy (e.g., 7)."""
    # 7 -> 49 -> 16 + 81 = 97 -> 81 + 49 = 130 -> 1 + 9 + 0 = 10 -> 1 + 0 = 1
    assert is_happy_number(7) is True

def test_is_happy_number_small_unhappy_number():
    """Tests a small number that is unhappy (e.g., 4)."""
    # 4 -> 16 -> 1 + 36 = 37 -> 9 + 49 = 58 -> 25 + 64 = 89 -> 64 + 81 = 145 -> 1 + 16 + 25 = 42 -> 16 + 4 = 20 -> 4 + 0 = 4 (cycle detected)
    assert is_happy_number(4) is False