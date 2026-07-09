import pytest
from collections import Counter
from source_module import sock_merchant

def test_sock_merchant_example_one():
    """Tests the behavior with the first example provided in the docstring."""
    colors = [10, 20, 20, 10, 10, 30, 50, 10, 20]
    # Counts: {10: 4, 20: 3, 30: 1, 50: 1}
    # Sum: 4//2 + 3//2 + 1//2 + 1//2 = 2 + 1 + 0 + 0 = 3
    assert sock_merchant(colors) == 3

def test_sock_merchant_example_two():
    """Tests the behavior with the second example provided in the docstring."""
    colors = [1, 1, 3, 3]
    # Counts: {1: 2, 3: 2}
    # Sum: 2//2 + 2//2 = 1 + 1 = 2
    assert sock_merchant(colors) == 2

def test_sock_merchant_even_counts():
    """Tests a case where all color counts are even."""
    colors = [5, 5, 5, 5, 1, 1]
    # Counts: {5: 4, 1: 2}
    # Sum: 4//2 + 2//2 = 2 + 1 = 3
    assert sock_merchant(colors) == 3

def test_sock_merchant_odd_counts():
    """Tests a case where some color counts are odd."""
    colors = [10, 10, 10, 20, 20, 30]
    # Counts: {10: 3, 20: 2, 30: 1}
    # Sum: 3//2 + 2//2 + 1//2 = 1 + 1 + 0 = 2
    assert sock_merchant(colors) == 2

def test_sock_merchant_single_color():
    """Tests the behavior when only one color is present."""
    colors = [7, 7, 7, 7]
    # Counts: {7: 4}
    # Sum: 4//2 = 2
    assert sock_merchant(colors) == 2

def test_sock_merchant_empty_list():
    """Tests the behavior with an empty list of colors."""
    colors = []
    # Counts: {}
    # Sum: sum() over an empty sequence is 0
    assert sock_merchant(colors) == 0

def test_sock_merchant_all_unique():
    """Tests the behavior when all colors are unique (count is 1 for each)."""
    colors = [1, 2, 3, 4]
    # Counts: {1: 1, 2: 1, 3: 1, 4: 1}
    # Sum: 1//2 + 1//2 + 1//2 + 1//2 = 0 + 0 + 0 + 0 = 0
    assert sock_merchant(colors) == 0

def test_sock_merchant_large_numbers():
    """Tests with larger integer values for colors."""
    colors = [100, 100, 200, 300]
    # Counts: {100: 2, 200: 1, 300: 1}
    # Sum: 2//2 + 1//2 + 1//2 = 1 + 0 + 0 = 1
    assert sock_merchant(colors) == 1