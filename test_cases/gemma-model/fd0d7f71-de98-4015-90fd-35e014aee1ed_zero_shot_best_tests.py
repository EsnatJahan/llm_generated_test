import pytest
from collections import Counter
from source_module import sock_merchant

def test_sock_merchant_example_one():
    """
    Tests the first example provided in the docstring: [10, 20, 20, 10, 10, 30, 50, 10, 20] should return 3.
    Counts: 10: 4, 20: 3, 30: 1, 50: 1
    Socks per color (integer division by 2): 4//2=2, 3//2=1, 1//2=0, 1//2=0
    Sum: 2 + 1 + 0 + 0 = 3
    """
    colors = [10, 20, 20, 10, 10, 30, 50, 10, 20]
    expected_output = 3
    assert sock_merchant(colors) == expected_output

def test_sock_merchant_example_two():
    """
    Tests the second example provided in the docstring: [1, 1, 3, 3] should return 2.
    Counts: 1: 2, 3: 2
    Socks per color (integer division by 2): 2//2=1, 2//2=1
    Sum: 1 + 1 = 2
    """
    colors = [1, 1, 3, 3]
    expected_output = 2
    assert sock_merchant(colors) == expected_output

def test_sock_merchant_empty_list():
    """
    Tests the edge case where the input list is empty.
    Counter({}) yields no values. The sum over an empty sequence is 0.
    """
    colors = []
    expected_output = 0
    assert sock_merchant(colors) == expected_output

def test_sock_merchant_all_same_color():
    """
    Tests a case where all socks are the same color.
    Input: [5, 5, 5, 5]
    Count: 5: 4
    Socks per color: 4 // 2 = 2
    Sum: 2
    """
    colors = [5, 5, 5, 5]
    expected_output = 2
    assert sock_merchant(colors) == expected_output

def test_sock_merchant_odd_counts():
    """
    Tests a case where color counts are odd, ensuring integer division handles the floor correctly.
    Input: [10, 10, 10, 20, 20]
    Count: 10: 3, 20: 2
    Socks per color: 3//2=1, 2//2=1
    Sum: 1 + 1 = 2
    """
    colors = [10, 10, 10, 20, 20]
    expected_output = 2
    assert sock_merchant(colors) == expected_output

def test_sock_merchant_single_color():
    """
    Tests a case with only one distinct color.
    Input: [7, 7, 7]
    Count: 7: 3
    Socks per color: 3 // 2 = 1
    Sum: 1
    """
    colors = [7, 7, 7]
    expected_output = 1
    assert sock_merchant(colors) == expected_output

def test_sock_merchant_large_numbers():
    """
    Tests with larger integer values to ensure arithmetic holds.
    Input: [100, 100, 100, 200]
    Count: 100: 3, 200: 1
    Socks per color: 3//2=1, 1//2=0
    Sum: 1 + 0 = 1
    """
    colors = [100, 100, 100, 200]
    expected_output = 1
    assert sock_merchant(colors) == expected_output