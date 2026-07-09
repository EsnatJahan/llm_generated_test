import pytest
from source_module import lucas_lehmer_test

def test_lucas_lehmer_test_p_less_than_2():
    """
    Test that lucas_lehmer_test raises a ValueError when p is less than 2.
    """
    with pytest.raises(ValueError) as excinfo:
        lucas_lehmer_test(p=1)
    assert "p should not be less than 2!" in str(excinfo.value)

    with pytest.raises(ValueError) as excinfo:
        lucas_lehmer_test(p=0)
    assert "p should not be less than 2!" in str(excinfo.value)

def test_lucas_lehmer_test_p_equals_2():
    """
    Test the base case where p=2, M_2 = 3, which is prime.
    """
    assert lucas_lehmer_test(p=2) is True

def test_lucas_lehmer_test_known_prime_p7():
    """
    Test the known case where p=7, M_7 = 127, which is prime.
    Based on doctest: lucas_lehmer_test(7) == True
    """
    assert lucas_lehmer_test(p=7) is True

def test_lucas_lehmer_test_known_composite_p11():
    """
    Test the known case where p=11, M_11 = 2047, which is composite (23 * 89).
    Based on doctest: lucas_lehmer_test(11) == False
    """
    assert lucas_lehmer_test(p=11) is False

def test_lucas_lehmer_test_small_prime_p3():
    """
    Test a small prime case, p=3. M_3 = 7, which is prime.
    p=3: loop runs p-2 = 1 time.
    s starts at 4.
    s = ((4*4) - 2) % 7 = 14 % 7 = 0.
    Returns True.
    """
    assert lucas_lehmer_test(p=3) is True

def test_lucas_lehmer_test_small_composite_p5():
    """
    Test a small composite case, p=5. M_5 = 31, which is prime.
    Wait, M_5 = 31 is prime. Let's check the logic for p=5.
    p=5: loop runs p-2 = 3 times.
    s starts at 4. m = 31.
    1. s = ((4*4) - 2) % 31 = 14 % 31 = 14
    2. s = ((14*14) - 2) % 31 = (196 - 2) % 31 = 194 % 31. 194 = 6*31 + 8. s = 8
    3. s = ((8*8) - 2) % 31 = (64 - 2) % 31 = 62 % 31 = 0.
    Returns True. (M_5=31 is prime, so this is correct)
    """
    assert lucas_lehmer_test(p=5) is True

def test_lucas_lehmer_test_p_equals_13():
    """
    Test p=13. M_13 = 8191, which is prime.
    p=13: loop runs 11 times.
    """
    assert lucas_lehmer_test(p=13) is True

def test_lucas_lehmer_test_p_equals_17():
    """
    Test p=17. M_17 = 131071, which is prime.
    p=17: loop runs 15 times.
    """
    assert lucas_lehmer_test(p=17) is True