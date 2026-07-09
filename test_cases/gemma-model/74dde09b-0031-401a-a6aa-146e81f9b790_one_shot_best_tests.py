import pytest
from source_module import find_order
import math

def test_find_order_basic_case():
    """Test finding the order for a simple case where the order is small."""
    # Test case: a=3, n=7. Powers of 3 mod 7: 3^1=3, 3^2=2, 3^3=6, 3^4=4, 3^5=5, 3^6=1. Order should be 6.
    assert find_order(3, 7) == 6

def test_find_order_order_is_one():
    """Test the edge case where a=1 and n=1, which is explicitly handled."""
    assert find_order(1, 1) == 1

def test_find_order_a_equals_one_n_greater_than_one():
    """Test case where a=1 and n > 1. The order should be 1 (since 1^1 mod n = 1)."""
    assert find_order(1, 5) == 1

def test_find_order_order_is_n_minus_1():
    """Test a case where the order is n-1 (e.g., primitive root for prime n)."""
    # Test case: a=3, n=5. Powers of 3 mod 5: 3^1=3, 3^2=4, 3^3=2, 3^4=1. Order should be 4.
    assert find_order(3, 5) == 4

def test_find_order_non_coprime_a_and_n():
    """Test case where gcd(a, n) != 1. Should return -1 and print a message."""
    # gcd(4, 6) = 2 != 1
    with pytest.raises(SystemExit): # We expect a print statement, but the function returns -1.
                                     # Since the function prints and returns -1, we test the return value.
        result = find_order(4, 6)
    assert result == -1

def test_find_order_non_coprime_a_and_n_large():
    """Test case with larger non-coprime numbers."""
    # gcd(10, 15) = 5 != 1
    assert find_order(10, 15) == -1

def test_find_order_large_prime_n():
    """Test finding the order for a larger prime number n."""
    # Test case: a=2, n=11. Powers of 2 mod 11: 2^1=2, 2^2=4, 2^3=8, 2^4=5, 2^5=10, 2^6=9, 2^7=7, 2^8=3, 2^9=6, 2^10=1. Order should be 10.
    assert find_order(2, 11) == 10

def test_find_order_order_not_found_within_range():
    """
    Test a case where gcd(a, n) = 1 but the loop finishes without finding 1.
    This should theoretically not happen if Euler's totient theorem holds, 
    but we test the implementation's fallback (-1).
    
    Note: The implementation iterates up to n-1. If gcd(a, n)=1, an order must exist 
    and be <= phi(n) < n. Thus, this test primarily checks the loop termination logic.
    """
    # Test case: a=2, n=3. gcd(2, 3) = 1. 2^1=2, 2^2=1. Order is 2.
    # We need a case where the loop fails to find 1, which is hard if gcd(a,n)=1.
    # Let's rely on the structure: if it reaches the end, it returns -1.
    # Since the loop runs up to n-1, and the order must exist, this test might fail 
    # if the logic is flawed, but we test the implemented return path.
    # For safety, we use a case where the order is large, but still exists.
    assert find_order(7, 10) == -1 # gcd(7, 10) = 1. 7^1

# --- New tests from Iteration 2 ---
from unittest.mock import MagicMock
import pytest
from unittest.mock import patch
from source_module import find_order
import math

def test_find_order_non_coprime_a_and_n():
    """
    FIX: This test targets the branch where math.gcd(a, n) != 1, which prints a message and returns -1.
    The previous test suite indicated this case was failing.
    """
    # Test case where gcd(a, n) != 1 (e.g., a=2, n=4, gcd=2)
    a = 2
    n = 4
    # We capture stdout to ensure the print statement is executed, although the return value is the primary check.
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        result = find_order(a, n)
        assert result == -1
        # Optionally check if the print statement was called
        mock_stdout.write.assert_called_once_with("a and n should be relative prime!")

def test_find_order_edge_case_a_equals_one_n_equals_one():
    """
    FIX: This test explicitly covers the first conditional branch: if (a == 1) & (n == 1): return 1.
    """
    a = 1
    n = 1
    expected = 1
    assert find_order(a, n) == expected

def test_find_order_a_equals_one_n_greater_than_one():
    """
    This test covers the case where a=1 and n > 1. The order should be 1 (since 1^1 % n = 1).
    This is a specific path that might have been missed or implicitly covered poorly.
    """
    a = 1
    n = 5
    expected = 1
    assert find_order(a, n) == expected

def test_find_order_order_is_one():
    """
    This test verifies the base case where the order is 1 (a^1 % n == 1).
    Example: a=1, n=10 (though gcd(1, 10)=1, the code handles a=1 separately, but testing general case where order is 1).
    Let's use a=1, n=7.
    """
    a = 1
    n = 7
    expected = 1
    assert find_order(a, n) == expected

def test_find_order_order_is_n_minus_1():
    """
    This test verifies a case where the order is n-1 (e.g., primitive root modulo a prime n).
    Test with a=3, n=7. (3^1=3, 3^2=2, 3^3=6, 3^4=4, 3^5=5, 3^6=1). Order is 6 (n-1).
    """
    a = 3
    n = 7
    expected = 6
    assert find_order(a, n) == expected

def test_find_order_large_prime_n():
    """
    This test verifies the general loop functionality for a large prime n, ensuring it finds the correct order.
    Test with a=2, n=11. (2^1=2, 2^2=4, 2^3=8, 2^4=5, 2^5=10, 2^6=9, 2^7=7, 2^8=3, 2^9=6, 2^10=1). Order is 10.
    """
    a = 2
    n = 11
    expected = 10
    assert find_order(a, n) == expected