import pytest
from source_module import z_function, go_next, find_pattern

def test_z_function_example_abracadabra():
    """Tests z_function with the example 'abracadabra'."""
    input_str = "abracadabra"
    expected = [0, 0, 0, 1, 0, 1, 0, 4, 0, 0, 1]
    assert z_function(input_str) == expected

def test_z_function_example_aaaa():
    """Tests z_function with the example 'aaaa'."""
    input_str = "aaaa"
    expected = [0, 3, 2, 1]
    assert z_function(input_str) == expected

def test_z_function_example_zxxzxxz():
    """Tests z_function with the example 'zxxzxxz'."""
    input_str = "zxxzxxz"
    expected = [0, 0, 0, 4, 0, 0, 1]
    assert z_function(input_str) == expected

def test_z_function_simple_string():
    """Tests z_function with a simple string 'abcde'."""
    input_str = "abcde"
    # Expected:
    # i=0: 0
    # i=1 ('bcde'): 0
    # i=2 ('cde'): 0
    # i=3 ('de'): 0
    # i=4 ('e'): 0
    expected = [0, 0, 0, 0, 0]
    assert z_function(input_str) == expected

def test_z_function_all_same_chars():
    """Tests z_function with a string of all the same characters 'aaaaa'."""
    input_str = "aaaaa"
    # Expected: [0, 4, 3, 2, 1]
    expected = [0, 4, 3, 2, 1]
    assert z_function(input_str) == expected

def test_z_function_empty_string():
    """Tests z_function with an empty string."""
    input_str = ""
    expected = []
    assert z_function(input_str) == expected

def test_z_function_single_character():
    """Tests z_function with a single character string 'a'."""
    input_str = "a"
    expected = [0]
    assert z_function(input_str) == expected

def test_go_next_true_condition():
    """Tests go_next when the condition for moving forward is met."""
    # i=1, z_result[1]=1. s[1]='b', s[2]='c'. They are not equal. go_next should return False.
    # Let's construct a case where it should be True.
    # s = "abab", z_result = [0, 0, 1, 2] (hypothetical)
    # If i=1, z_result[1]=0. go_next(1, [0,0,1,2], "abab") -> 1 + 0 < 4 (True) AND s[0] == s[1] ('a' == 'b' -> False)
    
    # Test case where s[z_result[i]] == s[i + z_result[i]] is True
    # s = "aaaa", z_result = [0, 3, 2, 1]
    # Test i=1: z_result[1]=3. 1 + 3 = 4. 4 < 4 is False. go_next should return False.
    
    # Test i=2: z_result[2]=2. 2 + 2 = 4. 4 < 4 is False. go_next should return False.
    
    # Let's test a case where it should be True: s = "abab", z_result = [0, 0, 1, 2] (if calculated)
    # If i=1, z_result[1]=0. 1 + 0 < 4 (True) AND s[0] == s[1] ('a' == 'b' -> False)
    
    # Test case where it should be True: s = "abab", z_result = [0,

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import z_function, go_next, find_pattern

def test_z_function_edge_case_empty_string():
    """
    Test z_function with an empty string to check initialization and return type.
    This covers the edge case of an empty input string.
    """
    # FIX: Test the empty string case explicitly, although it might have been covered
    # by a previous test, ensuring robustness for len(input_str) == 0.
    assert z_function("") == []

def test_z_function_single_character():
    """
    Test z_function with a single character string.
    This checks the base case where the loop range(1, len(input_str)) is empty.
    """
    # FIX: Explicitly test a single character string.
    assert z_function("a") == [0]

def test_z_function_simple_string():
    """
    Test z_function with a simple string to verify basic logic flow.
    """
    # FIX: Re-verify a simple case not explicitly listed in known values.
    # For 'aba': z_function('aba') should be [0, 0, 1]
    assert z_function("aba") == [0, 0, 1]

def test_z_function_all_same_chars():
    """
    Test z_function with a string composed of all the same characters (e.g., 'aaaa').
    This ensures the logic handles maximal overlaps correctly.
    """
    # FIX: Re-verify the 'aaaa' case, which is a known good case.
    assert z_function("aaaa") == [0, 3, 2, 1]

def test_z_function_abracadabra_known_value():
    """
    Test z_function with 'abracadabra' to confirm against the documented expected output.
    """
    # FIX: Verify the complex known case.
    expected = [0, 0, 0, 1, 0, 1, 0, 4, 0, 0, 1]
    assert z_function("abracadabra") == expected

def test_z_function_zxxzxxz_known_value():
    """
    Test z_function with 'zxxzxxz' to confirm against the documented expected output.
    """
    # FIX: Verify the third known case.
    expected = [0, 0, 0, 4, 0, 0, 1]
    assert z_function("zxxzxxz") == expected

def test_go_next_true_condition():
    """
    Test go_next when the condition for moving forward is met (i.e., match found).
    This covers the path where go_next returns True.
    """
    # FIX: Test the path where go_next returns True.
    # If z_result[i] is 1, and s[1] == s[i+1], it should return True.
    # Test with s='aaaa', i=1, z_result[1]=3. go_next(1, [0, 3, 2, 1], 'aaaa')
    # i + z_result[i] = 1 + 3 = 4. len(s) = 4. 4 < 4 is False. Should return False.
    # Let's test a case where it should be True.
    # Test with s='abab', i=0, z_result[0]=0. go_next(0, [0, 0, 1, 0], 'abab')
    # i + z_result[i] = 0. s[0] == s[0] (a==a). Should return True.
    assert go_next(0, [0, 0, 1, 0], "abab") is True

def test_go_next_false_condition():
    """
    Test go_next when the condition for moving forward is NOT met (i.e., mismatch or end of string).
    This covers the path where go_next returns False.
    """
    # FIX: Test the path where go_next returns False.
    # Test with s='abc', i=0, z_result[0]=0. go_next(0, [0, 0, 0], 'abc')
    # i + z_result[i] =