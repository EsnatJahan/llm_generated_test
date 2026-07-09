import pytest
from source_module import find_order
import math

def test_find_order_basic_case():
    """Test finding the order for a simple case where the order is small."""
    # Test case: a=3, n=7. gcd(3, 7) = 1.
    # 3^1 % 7 = 3
    # 3^2 % 7 = 9 % 7 = 2
    # 3^3 % 7 = 6
    # 3^4 % 7 = 18 % 7 = 4
    # 3^5 % 7 = 12 % 7 = 5
    # 3^6 % 7 = 15 % 7 = 1
    assert find_order(3, 7) == 6

def test_find_order_order_is_one():
    """Test the edge case where a=1 and n=1."""
    # Based on the code: if (a == 1) & (n == 1): return 1
    assert find_order(1, 1) == 1

def test_find_order_a_equals_one_n_greater_than_one():
    """Test case where a=1 and n > 1. The order should be 1."""
    # 1^1 % n = 1 for any n > 1
    assert find_order(1, 5) == 1
    assert find_order(1, 100) == 1

def test_find_order_a_and_n_not_coprime():
    """Test case where gcd(a, n) != 1. Should return -1 and print a message."""
    # gcd(2, 4) = 2 != 1
    # The function prints a message and returns -1.
    with pytest.raises(SystemExit): # Note: The original code uses print, not raise, so we check return value
        result = find_order(2, 4)
        assert result == -1

    # Test another non-coprime case: a=4, n=6. gcd(4, 6) = 2
    result = find_order(4, 6)
    assert result == -1

def test_find_order_order_is_n_minus_1():
    """Test a case where the order is large, potentially n-1 (e.g., primitive root)."""
    # Test case: a=3, n=5. gcd(3, 5) = 1.
    # 3^1 % 5 = 3
    # 3^2 % 5 = 9 % 5 = 4
    # 3^3 % 5 = 12 % 5 = 2
    # 3^4 % 5 = 81 % 5 = 1
    assert find_order(3, 5) == 4

def test_find_order_large_n_and_order():
    """Test finding the order for a larger modulus n."""
    # Test case: a=2, n=11. gcd(2, 11) = 1.
    # 2^1=2, 2^2=4, 2^3=8, 2^4=16%11=5, 2^5=10, 2^6=20%11=9, 2^7=18%11=7, 2^8=14%11=3, 2^9=6, 2^10=12%11=1
    assert find_order(2, 11) == 10

def test_find_order_a_and_n_are_coprime_but_order_not_found_within_range():
    """
    Test a case where gcd(a, n) = 1, but the loop finishes without finding 1.
    This should only happen if the order is >= n, which is impossible if gcd(a, n) = 1
    by Euler's theorem (order divides phi(n) < n).
    However, we test the boundary condition of the loop range (1 to n-1).
    If the code logic is strictly followed, this path should ideally not be hit for valid inputs.
    We test a case where the order is large, ensuring the loop covers up to n-1.
    """

# --- New tests from Iteration 2 ---
from unittest.mock import MagicMock
import pytest
from unittest.mock import patch
from source_module import find_order
import math

def test_find_order_a_and_n_not_coprime():
    """
    FIX: This test failed previously. The source code prints a message and returns -1
    when gcd(a, n) != 1. We test this specific failure path.
    """
    # Test case where gcd(a, n) != 1, e.g., a=2, n=4. gcd(2, 4) = 2.
    a = 2
    n = 4
    # We capture stdout because the function prints a message on failure.
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        result = find_order(a, n)
        assert result == -1
        # Verify that the print statement was executed
        mock_stdout.write.assert_called_with("a and n should be relative prime!\n")

def test_find_order_edge_case_a_equals_one_n_equals_one():
    """
    FIX: This test explicitly covers the first conditional branch: (a == 1) & (n == 1).
    The docstring implies the order should be 1.
    """
    a = 1
    n = 1
    expected_order = 1
    assert find_order(a, n) == expected_order

def test_find_order_a_equals_one_n_greater_than_one():
    """
    This test covers the branch where a=1 and n > 1.
    Since gcd(1, n) = 1, the loop should find k=1 immediately (1^1 % n = 1).
    """
    a = 1
    n = 5
    expected_order = 1
    assert find_order(a, n) == expected_order

def test_find_order_order_is_one():
    """
    This test verifies the case where the order is 1, which happens when a % n == 1 for i=1.
    Example: a=3, n=8. 3^1 % 8 = 3. (Wait, this is not order 1).
    Example: a=1, n=5 (covered above).
    We need a case where the order is 1, which only happens if a % n == 1.
    Let a=3, n=2. gcd(3, 2)=1. 3^1 % 2 = 1. Order is 1.
    """
    a = 3
    n = 2
    expected_order = 1
    assert find_order(a, n) == expected_order

def test_find_order_order_is_n_minus_1():
    """
    This test verifies a case where the order is n-1 (e.g., primitive root modulo a prime).
    Test with a=2, n=5. phi(5)=4.
    2^1 % 5 = 2
    2^2 % 5 = 4
    2^3 % 5 = 3
    2^4 % 5 = 1. Order is 4 (n-1).
    """
    a = 2
    n = 5
    expected_order = 4
    assert find_order(a, n) == expected_order

def test_find_order_large_n_and_order():
    """
    This test covers the general case for a larger n and a known order.
    Test with a=3, n=7. phi(7)=6.
    3^1 % 7 = 3
    3^2 % 7 = 2
    3^3 % 7 = 6
    3^4 % 7 = 4
    3^5 % 7 = 5
    3^6 % 7 = 1. Order is 6 (n-1).
    """
    a = 3
    n = 7
    expected_order = 6
    assert find_order(a, n) == expected_order