import pytest
from collections import Counter
from source_module import get_factors, get_greatest_common_divisor

def test_get_factors_positive_integer_standard():
    """Test get_factors with a standard positive integer (45)."""
    expected = Counter({3: 2, 5: 1})
    assert get_factors(45) == expected

def test_get_factors_positive_integer_highly_composite():
    """Test get_factors with a highly composite number (2520)."""
    expected = Counter({2: 3, 3: 2, 5: 1, 7: 1})
    assert get_factors(2520) == expected

def test_get_factors_positive_integer_prime():
    """Test get_factors with a prime number (23)."""
    expected = Counter({23: 1})
    assert get_factors(23) == expected

def test_get_factors_positive_integer_one():
    """Test get_factors with 1."""
    expected = Counter({1: 1})
    assert get_factors(1) == expected

def test_get_factors_edge_case_zero():
    """Test get_factors with 0, expecting TypeError."""
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(0)

def test_get_factors_edge_case_negative():
    """Test get_factors with a negative number, expecting TypeError."""
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(-1)

def test_get_factors_edge_case_float():
    """Test get_factors with a float, expecting TypeError."""
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(1.5)

def test_get_factors_with_custom_factor_start():
    """Test get_factors starting with a factor greater than 2."""
    # Factors of 12: 2, 3, 4, 6, 12
    # If starting factor is 3:
    # 12 % 3 == 0 -> factors[3]+=1, recurse(4)
    # 4 % 3 != 0 -> recurse(4, factor=4)
    # 4 == 4 -> factors[4]+=1, return
    # 12 % 4 == 0 -> factors[4]+=1, recurse(3) -> (This path is complex, let's rely on known behavior or simpler cases)
    
    # Testing with 12, starting factor 3
    # 12 % 3 == 0 -> factors={3:1}, recurse(4)
    # 4 % 4 == 0 -> factors={3:1, 4:1}, return
    expected = Counter({3: 1, 4: 1})
    assert get_factors(12, factor=3) == expected

def test_get_factors_with_custom_factor_none():
    """Test get_factors when factors is None (default behavior)."""
    expected = Counter({2: 3, 3: 2, 5: 1, 7: 1})
    assert get_factors(2520, factors=None) == expected

def test_get_factors_with_existing_factors():
    """Test get_factors when an initial factor counter is provided."""
    # Test with 45, starting with factor 2 (which shouldn't be a factor)
    # 45 % 2 != 0 -> recurse(45, factor=3)
    # 45 % 3 == 0 -> factors={3:1}, recurse(15)
    # 15 % 3 == 0 -> factors={3:2}, recurse(5)
    # 5 % 3 != 0 -> recurse(5, factor=4)
    # 5 % 4 != 0 -> recurse(5, factor=5)
    # 5 == 5 -> factors={3:2, 5:1}, return
    expected = Counter({3: 2, 5: 1})
    assert get_factors(45, factors=Counter(), factor=2) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from collections import Counter
from source_module import get_factors, get_greatest_common_divisor

def test_get_factors_recursive_path_success():
    """
    FIX: Testing the recursive path where number % factor > 0, ensuring it correctly calls
    get_factors with factor + 1. This covers the 'else we increase factor by one' logic.
    """
    # Test case: number = 10, factor starts at 2. 10 % 2 == 0. factors[2] += 1. Recurse with get_factors(5, factors, 2).
    # get_factors(5, factors, 2): 5 % 2 != 0. Recurse with get_factors(5, factors, 3).
    # get_factors(5, factors, 3): 5 % 3 != 0. Recurse with get_factors(5, factors, 4).
    # get_factors(5, factors, 4): 5 % 4 != 0. Recurse with get_factors(5, factors, 5).
    # get_factors(5, factors, 5): 5 == 5. factors[5] += 1. Returns factors.
    
    result = get_factors(10)
    expected = Counter({2: 1, 5: 1})
    assert result == expected

def test_get_factors_boundary_case_one():
    """
    Testing the base case for number = 1, which should return Counter({1: 1}).
    This covers the first match case in the function.
    """
    result = get_factors(1)
    expected = Counter({1: 1})
    assert result == expected

def test_get_factors_edge_case_zero_raises_type_error():
    """
    Testing the case where number is 0, which should raise a TypeError as per doctest.
    This covers the initial match case handling for non-positive numbers.
    """
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(0)

def test_get_factors_edge_case_negative_raises_type_error():
    """
    Testing the case where number is negative, which should raise a TypeError as per doctest.
    This covers the initial match case handling for non-positive numbers.
    """
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(-1)

def test_get_factors_edge_case_float_raises_type_error():
    """
    Testing the case where number is a float, which should raise a TypeError as per doctest.
    This covers the initial match case handling for non-integer numbers.
    """
    with pytest.raises(TypeError, match="number must be integer and greater than zero"):
        get_factors(1.5)

def test_get_factors_with_initial_factors_argument():
    """
    Testing the function when an initial 'factors' Counter is provided, ensuring it is used correctly.
    This tests the initialization logic: factors = factors or Counter().
    """
    initial_factors = Counter({2: 10})
    # get_factors(12, factors=initial_factors, factor=2)
    # 12 % 2 == 0. factors[2] becomes 11. Recurse with get_factors(6, initial_factors, 2).
    # 6 % 2 == 0. factors[2] becomes 12. Recurse with get_factors(3, initial_factors, 2).
    # 3 % 2 != 0. Recurse with get_factors(3, initial_factors, 3).
    # 3 == 3. factors[3] becomes 1. Returns updated factors.
    
    result = get_factors(12, factors=initial_factors, factor=2)
    expected = Counter({2: 12, 3: 1})
    assert result == expected

def test_get_greatest_common_divisor_standard_case_18_45():
    """
    Testing the GCD of two standard numbers (18, 45) which should result in 9.
    This verifies the logic path for get_greatest_common_divisor.
    """
    result = get_