from __future__ import annotations
import pytest
from source_module import is_palindrome, solution

def test_is_palindrome_integer_true():
    """Test is_palindrome with an integer that is a palindrome."""
    assert is_palindrome(909) is True

def test_is_palindrome_integer_false():
    """Test is_palindrome with an integer that is not a palindrome."""
    assert is_palindrome(908) is False

def test_is_palindrome_string_true():
    """Test is_palindrome with a string that is a palindrome."""
    assert is_palindrome('10101') is True

def test_is_palindrome_string_false():
    """Test is_palindrome with a string that is not a palindrome."""
    assert is_palindrome('10111') is False

def test_is_palindrome_integer_single_digit():
    """Test is_palindrome with a single-digit integer (always true)."""
    assert is_palindrome(7) is True

def test_is_palindrome_integer_zero():
    """Test is_palindrome with zero."""
    assert is_palindrome(0) is True

def test_is_palindrome_string_empty():
    """Test is_palindrome with an empty string."""
    assert is_palindrome('') is True

def test_is_palindrome_mixed_type_int():
    """Test is_palindrome with an integer passed as input."""
    assert is_palindrome(121) is True

def test_is_palindrome_mixed_type_str():
    """Test is_palindrome with a string passed as input."""
    assert is_palindrome('121') is True

def test_is_palindrome_non_palindrome_int():
    """Test is_palindrome with a non-palindrome integer."""
    assert is_palindrome(123) is False

def test_is_palindrome_non_palindrome_str():
    """Test is_palindrome with a non-palindrome string."""
    assert is_palindrome('123') is False

def test_solution_known_large_limit():
    """Test solution with the maximum documented limit (1,000,000)."""
    assert solution(1000000) == 872187

def test_solution_known_medium_limit():
    """Test solution with a medium limit (500,000)."""
    assert solution(500000) == 286602

def test_solution_known_small_limit():
    """Test solution with a small limit (100,000)."""
    assert solution(100000) == 286602

def test_solution_known_very_small_limit():
    """Test solution with a very small limit (1000)."""
    assert solution(1000) == 1772

def test_solution_known_boundary_limit_100():
    """Test solution with a boundary limit (100)."""
    assert solution(100) == 157

def test_solution_known_limit_10():
    """Test solution with a very small limit (10)."""
    assert solution(10) == 25

def test_solution_edge_case_limit_2():
    """Test solution with limit 2."""
    assert solution(2) == 1

def test_solution_edge_case_limit_1():
    """Test solution with limit 1 (should return 0 as range(1, 1) is empty)."""
    assert solution(1) == 0