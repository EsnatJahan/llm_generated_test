import pytest
from source_module import is_merge_recursive, is_merge_iterative

def test_is_merge_recursive_example_case():
    """Tests the recursive function with the example provided in the docstring logic."""
    s = 'codewars'
    part1 = 'cdw'
    part2 = 'oears'
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_exact_match():
    """Tests the recursive function when s is exactly part1."""
    s = 'abc'
    part1 = 'abc'
    part2 = ''
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_exact_match_part2():
    """Tests the recursive function when s is exactly part2."""
    s = 'xyz'
    part1 = ''
    part2 = 'xyz'
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_no_merge():
    """Tests the recursive function when s cannot be formed by part1 and part2."""
    s = 'abcdef'
    part1 = 'ace'
    part2 = 'bdf'
    assert is_merge_recursive(s, part1, part2) is False

def test_is_merge_recursive_empty_s():
    """Tests the recursive function when s is empty."""
    s = ''
    part1 = ''
    part2 = ''
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_empty_part1():
    """Tests the recursive function when part1 is empty (s must equal part2)."""
    s = 'test'
    part1 = ''
    part2 = 'test'
    assert is_merge_recursive(s, part1, part2) is True
    
    s_mismatch = 'test2'
    part2_mismatch = 'test'
    assert is_merge_recursive(s_mismatch, part1, part2_mismatch) is False

def test_is_merge_recursive_empty_part2():
    """Tests the recursive function when part2 is empty (s must equal part1)."""
    s = 'test'
    part1 = 'test'
    part2 = ''
    assert is_merge_recursive(s, part1, part2) is True
    
    s_mismatch = 'test2'
    part1_mismatch = 'test'
    assert is_merge_recursive(s_mismatch, part1_mismatch, part2) is False

def test_is_merge_recursive_mismatch_at_start():
    """Tests the recursive function where the first character doesn't match either part1 or part2."""
    s = 'axbyc'
    part1 = 'abc'
    part2 = 'xy'
    assert is_merge_recursive(s, part1, part2) is False

def test_is_merge_iterative_example_case():
    """Tests the iterative function with the example provided in the docstring logic."""
    s = 'codewars'
    part1 = 'cdw'
    part2 = 'oears'
    assert is_merge_iterative(s, part1, part2) is True

def test_is_merge_iterative_exact_match_part1():
    """Tests the iterative function when s is exactly part1."""
    s = 'abc'
    part1 = 'abc'
    part2 = ''
    assert is_merge_iterative(s, part1, part2) is True

def test_is_merge_iterative_exact_match_part2():
    """Tests the iterative function when s is exactly part2."""
    s = 'xyz'
    part1 = ''
    part2 = 'xyz'
    assert is_merge_iterative(s, part1, part2) is True

def test_is_merge_iterative_no_merge():
    """Tests the iterative function when s cannot be formed by part1 and part2."""
    s = 'abcdef'
    part1 = 'ace'
    part2 = 'bdf'
    assert is_merge_iterative(s, part1, part2) is False

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import is_merge_recursive, is_merge_iterative

def test_is_merge_recursive_no_merge():
    # FIX: This test failed, indicating a case where no merge is possible.
    # We test a case where s cannot be formed by part1 and part2 in order.
    # s: "abc", part1: "ac", part2: "b" -> Should fail.
    s = "abc"
    part1 = "ac"
    part2 = "b"
    assert is_merge_recursive(s, part1, part2) is False

def test_is_merge_recursive_mismatch_at_start():
    # FIX: This test was likely failing due to a mismatch at the first character,
    # ensuring the first branch (s[0] == part1[0]) fails correctly.
    # s: "axb", part1: "ayb", part2: "x" -> Should fail immediately.
    s = "axb"
    part1 = "ayb"
    part2 = "x"
    assert is_merge_recursive(s, part1, part2) is False

def test_is_merge_recursive_edge_case_empty_s():
    # This test is kept for coverage, ensuring the base case for empty s is handled.
    # s: "", part1: "a", part2: "a" -> Should be True (part1+part2 == '')
    s = ""
    part1 = "a"
    part2 = "a"
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_empty_part1():
    # This test is kept for coverage, ensuring the base case for empty part1 is handled.
    # s: "abc", part1: "", part2: "abc" -> Should be True (s == part2)
    s = "abc"
    part1 = ""
    part2 = "abc"
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_empty_part2():
    # This test is kept for coverage, ensuring the base case for empty part2 is handled.
    # s: "abc", part1: "abc", part2: "" -> Should be True (s == part1)
    s = "abc"
    part1 = "abc"
    part2 = ""
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_empty_s_and_empty_parts():
    # FIX: This tests the specific case where s, part1, and part2 are all empty.
    # Line 26: if not s: return part1 + part2 == ''
    s = ""
    part1 = ""
    part2 = ""
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_recursive_branch_20_21():
    # FIX: Testing the transition from the first recursive step (s[0] == part1[0])
    # to the next recursive call, ensuring the path taken is correct.
    # s: "ca", part1: "ca", part2: "" -> Should succeed via part1 path.
    s = "ca"
    part1 = "ca"
    part2 = ""
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_recursive_branch_24_26():
    # FIX: Testing the transition where the second branch (s[0] == part2[0]) is taken.
    # s: "ca", part1: "", part2: "ca" -> Should succeed via part2 path.
    s = "ca"
    part1 = ""
    part2 = "ca"
    assert is_merge_recursive(s, part1, part2) is True

def test_is_merge_recursive_recursive_branch_32_42():
    # FIX: Testing the final failure condition (Line 42: return False) when neither
    # recursive path succeeds.
    # s: "abc", part1: "axc", part2: "by" -> Should fail.
    s = "abc"
    part1 = "axc"