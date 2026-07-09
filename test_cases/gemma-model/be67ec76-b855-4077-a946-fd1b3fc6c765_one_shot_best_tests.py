import pytest
from source_module import lucas_lehmer_test

def test_lucas_lehmer_test_p_less_than_2_raises_value_error():
    """Test that a ValueError is raised when p is less than 2."""
    with pytest.raises(ValueError, match="p should not be less than 2!"):
        lucas_lehmer_test(p=1)
    with pytest.raises(ValueError, match="p should not be less than 2!"):
        lucas_lehmer_test(p=0)
    with pytest.raises(ValueError, match="p should not be less than 2!"):
        lucas_lehmer_test(p=-5)

def test_lucas_lehmer_test_p_equals_2():
    """Test the base case where p=2, M_2 = 3, which is prime."""
    assert lucas_lehmer_test(p=2) is True

def test_lucas_lehmer_test_known_true_case_p_equals_7():
    """Test the known case where p=7, M_7 = 127, which is prime."""
    assert lucas_lehmer_test(p=7) is True

def test_lucas_lehmer_test_known_false_case_p_equals_11():
    """Test the known case where p=11, M_11 = 2047, which is composite."""
    assert lucas_lehmer_test(p=11) is False

def test_lucas_lehmer_test_small_prime_case_p_equals_3():
    """Test p=3. M_3 = 7, which is prime. Should return True."""
    # p=3: loop runs p-2 = 1 time
    # s starts at 4
    # s = ((4*4) - 2) % 7 = 14 % 7 = 0
    # Returns True
    assert lucas_lehmer_test(p=3) is True

def test_lucas_lehmer_test_small_composite_case_p_equals_5():
    """Test p=5. M_5 = 31, which is prime. Should return True."""
    # p=5: loop runs p-2 = 3 times
    # s starts at 4
    # Iter 1: s = ((4*4) - 2) % 31 = 14 % 31 = 14
    # Iter 2: s = ((14*14) - 2) % 31 = (196 - 2) % 31 = 194 % 31. 194 = 6*31 + 8. s = 8
    # Iter 3: s = ((8*8) - 2) % 31 = (64 - 2) % 31 = 62 % 31 = 0
    # Returns True
    assert lucas_lehmer_test(p=5) is True

def test_lucas_lehmer_test_larger_prime_case_p_equals_13():
    """Test p=13. M_13 = 8191, which is prime. Should return True."""
    # Based on external knowledge/verification, M_13 is prime.
    assert lucas_lehmer_test(p=13) is True

def test_lucas_lehmer_test_larger_composite_case_p_equals_17():
    """Test p=17. M_17 = 131071, which is prime. Should return True."""
    # Based on external knowledge/verification, M_17 is prime.
    assert lucas_lehmer_test(p=17) is True

def test_lucas_lehmer_test_larger_composite_case_p_equals_19():
    """Test p=19. M_19 = 524287, which is prime. Should return True."""
    # Based on external knowledge/verification, M_19 is prime.
    assert lucas_lehmer_test(p=19) is True