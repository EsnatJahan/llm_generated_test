import pytest
from source_module import z_function, go_next, find_pattern

def test_z_function_abracadabra_known_value():
    """Tests z_function with the string 'abracadabra' against the known result."""
    expected = [0, 0, 0, 1, 0, 1, 0, 4, 0, 0, 1]
    assert z_function("abracadabra") == expected

def test_z_function_aaaa_known_value():
    """Tests z_function with the string 'aaaa' against the known result."""
    expected = [0, 3, 2, 1]
    assert z_function("aaaa") == expected

def test_z_function_zxxzxxz_known_value():
    """Tests z_function with the string 'zxxzxxz' against the known result."""
    expected = [0, 0, 0, 4, 0, 0, 1]
    assert z_function("zxxzxxz") == expected

def test_z_function_empty_string():
    """Tests z_function with an empty string."""
    assert z_function("") == []

def test_z_function_single_character():
    """Tests z_function with a single character string."""
    assert z_function("a") == [0]

def test_go_next_true_condition():
    """Tests go_next when the condition for moving forward is met."""
    # s = "abab", i = 0, z_result[0] = 0. Check s[0] == s[0] (always true, but check boundary)
    # Let's construct a scenario where it should return True based on the logic:
    # i + z_result[i] < len(s) AND s[z_result[i]] == s[i + z_result[i]]
    s = "aaaa"
    z_result = [0, 3, 2, 1] # Example result for "aaaa"
    i = 0
    # i + z_result[i] = 0 + 0 = 0. 0 < 4. s[0] == s[0] ('a' == 'a'). Should be True if we test the logic path.
    # However, the function is designed to check if the match continues.
    # For i=0, z_result[0]=0. go_next(0, z_result, "aaaa") -> 0 + 0 < 4 and s[0] == s[0] -> True
    assert go_next(0, z_result, s) is True

def test_go_next_false_condition_mismatch():
    """Tests go_next when the condition for moving forward is not met due to mismatch."""
    s = "abac"
    z_result = [0, 0, 1, 0] # Hypothetical z-result
    i = 0
    # i + z_result[i] = 0 + 0 = 0. 0 < 4. s[0] == s[0] ('a' == 'a'). This will be True.
    
    # Let's construct a case where it should be False:
    s = "abac"
    z_result = [0, 0, 1, 0]
    i = 1
    # i + z_result[i] = 1 + 0 = 1. 1 < 4. s[0] == s[1] ('a' == 'b'). Should be False.
    assert go_next(1, z_result, s) is False

def test_go_next_false_condition_out_of_bounds():
    """Tests go_next when the index calculation goes out of bounds."""
    s = "abc"
    z_result = [0, 0, 0]
    i = 2
    # i + z_result[i] = 2 + 0 = 2. 2 < 3. s[0] == s[2] ('a' == 'c'). False.
    # Let's test the boundary condition where i + z_result[i] == len(s)
    s = "abc"
    z_result = [0, 0, 1] # If z_result[2] was 1
    i = 2

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import z_function, go_next, find_pattern

def test_z_function_edge_case_empty_string():
    """Test z_function with an empty string, covering initialization and loop bounds."""
    # FIX: Ensure the empty string case is robustly tested, which was likely covered but good to re-verify.
    assert z_function("") == []

def test_z_function_single_character():
    """Test z_function with a single character string."""
    # FIX: Test a minimal non-empty string.
    assert z_function("a") == [0]

def test_z_function_aaaa_known_value():
    """Test z_function with 'aaaa', verifying known doctest result."""
    # This test verifies the known behavior for 'aaaa'.
    assert z_function("aaaa") == [0, 3, 2, 1]

def test_z_function_abracadabra_known_value():
    """Test z_function with 'abracadabra', verifying known doctest result."""
    # This test verifies the known behavior for 'abracadabra'.
    expected = [0, 0, 0, 1, 0, 1, 0, 4, 0, 0, 1]
    assert z_function("abracadabra") == expected

def test_z_function_zxxzxxz_known_value():
    """Test z_function with 'zxxzxxz', verifying known doctest result."""
    # This test verifies the known behavior for 'zxxzxxz'.
    assert z_function("zxxzxxz") == [0, 0, 0, 4, 0, 0, 1]

def test_z_function_abab_example():
    """Test z_function with 'abab' to verify the core logic described in the docstring (e.g., second index value would be 2)."""
    # FIX: Test a simple repeating pattern to check the interval logic.
    # For 'abab':
    # i=0: 0
    # i=1 ('b'): z[1]=0
    # i=2 ('a'): z[2]=2 (prefix 'ab' matches 'ab')
    # i=3 ('b'): z[3]=0
    assert z_function("abab") == [0, 0, 2, 0]

def test_go_next_true_condition():
    """Test go_next when the condition for extending the match is met."""
    # This test covers the path where s[z_result[i]] == s[i + z_result[i]] and boundary is not hit.
    s = "aaaaa"
    z_result = [0, 4, 3, 2, 1] # Hypothetical z_result values
    i = 1
    # i + z_result[i] = 1 + 4 = 5. len(s) = 5. 5 < 5 is False. Wait, let's construct a case where it is true.
    
    # Construct a case where go_next should return True:
    # If i=1, z_result[1]=1. We check s[1] == s[2].
    s_test = "aaaa"
    z_result_test = [0, 3, 2, 1] # Actual result for "aaaa"
    i_test = 1
    # i + z_result[i] = 1 + 3 = 4. len(s) = 4. 4 < 4 is False. This path is hard to hit without careful setup.
    
    # Let's test the condition explicitly based on the function logic: i + z_result[i] < len(s) AND s[z_result[i]] == s[i + z_result[i]]
    s_long = "ababa" # len=5
    # If i=1, z_result[1]=3 (prefix "aba" matches "aba")
    # i + z_result[i] = 1 + 3 = 4. 4 < 5 (True).
    # s[z_result[1]] = s[3] = 'b'
    # s[i + z_result[1]] = s[4] = 'a'
    # 'b' != 'a'. So go_