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

def test_is_palindrome_single_digit():
    """Test is_palindrome with a single digit (always true)."""
    assert is_palindrome(5) is True
    assert is_palindrome('7') is True

def test_is_palindrome_empty_string():
    """Test is_palindrome with an empty string (should be true as "" == ""[::-1])."""
    assert is_palindrome("") is True

def test_is_palindrome_mixed_case_string():
    """Test is_palindrome with a string where case matters (it should be case-sensitive)."""
    assert is_palindrome('AbBa') is False

def test_is_palindrome_large_number():
    """Test is_palindrome with a larger number."""
    assert is_palindrome(12321) is True
    assert is_palindrome(123221) is False

def test_solution_boundary_n_one():
    """Test solution with the boundary condition n=1."""
    assert solution(1) == 0

def test_solution_boundary_n_two():
    """Test solution with the boundary condition n=2."""
    # Numbers less than 2: only 1. 1 is palindrome in base 10 ('1') and base 2 ('1'). Sum = 1.
    assert solution(2) == 1

def test_solution_small_n_ten():
    """Test solution for a small boundary case n=10."""
    # Numbers < 10: 1, 2, 3, 4, 5, 6, 7, 8, 9
    # Palindromes:
    # 1: Pal(10)=T, Pal(2)=T. Sum += 1
    # 2: Pal(10)=T, Pal(10)=T. Sum += 2
    # 3: Pal(10)=T, Pal(11)=F.
    # 4: Pal(10)=T, Pal(100)=F.
    # 5: Pal(10)=T, Pal(101)=T. Sum += 5
    # 6: Pal(10)=T, Pal(110)=F.
    # 7: Pal(10)=T, Pal(111)=T. Sum += 7
    # 8: Pal(10)=T, Pal(1000)=F.
    # 9: Pal(10)=T, Pal(1001)=T. Sum += 9
    # Total: 1 + 2 + 5 + 7 + 9 = 24. Wait, doctest says 25. Let's re-check the logic for 10.
    # i=1: Pal(1) T, Pal(1) T. total=1
    # i=2: Pal(2) T, Pal(10) T. total=1+2=3
    # i=3: Pal(3) T, Pal(11) F.
    # i=4: Pal(4) T, Pal(100) F.
    # i=5: Pal(5) T, Pal(101) T. total=3+5=8
    # i=6: Pal(6) T, Pal(110) F.
    # i=7: Pal(7) T, Pal(111) T. total=8+7=15
    # i=8: Pal(8) T, Pal(1000) F.
    # i=9: Pal(9) T, Pal(1001) T. total=15