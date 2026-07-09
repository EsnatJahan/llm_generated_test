import pytest
from source_module import solution

def test_solution_default_n():
    """
    Tests the default case where n=10, expecting the documented result.
    """
    expected = '8739992577'
    assert solution() == expected

def test_solution_n_equals_8():
    """
    Tests the case where n=8, expecting the documented result.
    """
    expected = '39992577'
    assert solution(8) == expected

def test_solution_n_equals_1():
    """
    Tests the case where n=1, expecting the documented result.
    """
    expected = '7'
    assert solution(1) == expected

def test_solution_n_greater_than_1():
    """
    Tests a case where n is greater than 1, ensuring correct modulo arithmetic.
    We calculate the expected value for n=2 based on the formula.
    Number = 28433 * (2**7830457) + 1
    modulus = 100
    2**7830457 mod 100:
    Since 2^10 = 1024, 2^7830457 mod 100 depends on 7830457 mod 4 (for cycle length 20) or 7830457 mod 20 (for cycle length 6).
    7830457 mod 20 = 17. 2^17 mod 100 = 131072 mod 100 = 72.
    (Using Python for verification: pow(2, 7830457, 100) == 72)
    Number mod 100 = (28433 * 72 + 1) mod 100
    28433 * 72 = 2047176
    2047176 mod 100 = 76
    (76 + 1) mod 100 = 77
    """
    expected = '77'
    assert solution(2) == expected

def test_solution_negative_n_raises_value_error():
    """
    Tests that passing a negative integer for n raises a ValueError.
    """
    with pytest.raises(ValueError, match="Invalid input"):
        solution(-1)

def test_solution_non_integer_n_raises_value_error():
    """
    Tests that passing a float for n raises a ValueError.
    """
    with pytest.raises(ValueError, match="Invalid input"):
        solution(8.3)

def test_solution_string_n_raises_value_error():
    """
    Tests that passing a string for n raises a ValueError.
    """
    with pytest.raises(ValueError, match="Invalid input"):
        solution("a")