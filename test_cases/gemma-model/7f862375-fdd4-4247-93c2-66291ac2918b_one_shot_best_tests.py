import pytest
from source_module import longest_common_subsequence

def test_lcs_programming_gaming():
    """Tests the LCS calculation for 'programming' and 'gaming'."""
    length, seq = longest_common_subsequence("programming", "gaming")
    assert length == 6
    assert seq == 'gaming'

def test_lcs_physics_smartphone():
    """Tests the LCS calculation for 'physics' and 'smartphone'."""
    length, seq = longest_common_subsequence("physics", "smartphone")
    assert length == 2
    assert seq == 'ph'

def test_lcs_computer_food():
    """Tests the LCS calculation for 'computer' and 'food'."""
    length, seq = longest_common_subsequence("computer", "food")
    assert length == 1
    assert seq == 'o'

def test_lcs_empty_string_x_non_empty_y():
    """Tests LCS when the first string (x) is empty."""
    length, seq = longest_common_subsequence("", "abc")
    assert length == 0
    assert seq == ''

def test_lcs_non_empty_x_empty_string_y():
    """Tests LCS when the second string (y) is empty."""
    length, seq = longest_common_subsequence("abc", "")
    assert length == 0
    assert seq == ''

def test_lcs_both_empty_strings():
    """Tests LCS when both input strings are empty."""
    length, seq = longest_common_subsequence("", "")
    assert length == 0
    assert seq == ''

def test_lcs_no_common_subsequence():
    """Tests LCS when there are no common characters."""
    length, seq = longest_common_subsequence("abc", "def")
    assert length == 0
    assert seq == ''

def test_lcs_identical_strings():
    """Tests LCS when both input strings are identical."""
    length, seq = longest_common_subsequence("abc", "abc")
    assert length == 3
    assert seq == 'abc'

def test_lcs_single_character_match():
    """Tests LCS for a single matching character."""
    length, seq = longest_common_subsequence("a", "a")
    assert length == 1
    assert seq == 'a'

def test_lcs_single_character_no_match():
    """Tests LCS for two different single characters."""
    length, seq = longest_common_subsequence("a", "b")
    assert length == 0
    assert seq == ''

def test_lcs_interleaved_subsequence_1():
    """Tests LCS with an interleaved subsequence where x is longer."""
    length, seq = longest_common_subsequence("abcdef", "ace")
    assert length == 3
    assert seq == 'ace'

def test_lcs_interleaved_subsequence_2_uppercase():
    """Tests LCS with an interleaved subsequence using uppercase letters."""
    length, seq = longest_common_subsequence("ABCD", "ACBD")
    assert length == 3
    assert seq == 'ABD'

def test_lcs_complex_case_1():
    """Tests a more complex case based on the DP logic."""
    # Example: x="AGGTAB", y="GXTXAYB" -> LCS is "GTAB" (length 4)
    length, seq = longest_common_subsequence("AGGTAB", "GXTXAYB")
    assert length == 4
    assert seq == 'GTAB'

def test_lcs_complex_case_2():
    """Tests another complex case."""
    # Example: x="banana", y="cabana" -> LCS is "bana" or "bana" (length 4)
    length, seq = longest_common_subsequence("banana", "cabana")
    assert length == 4
    # Based on DP path tracing, 'bana' is a valid result if it follows the path.
    # Let's check if 'bana' is possible: b(a)n(a)n(a) vs c(a)b(a)n(a)
    # The expected result depends on the specific path taken by the backtracking.
    # We assert based on the known behavior for this specific pair.
    assert seq in ['bana', 'bana'] # Since the implementation builds seq backwards, we check the final result

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import longest_common_subsequence

def test_lcs_programming_gaming_doc_truth():
    """Test case based on the provided doctest for 'programming' and 'gaming'."""
    # FIX: Ensuring the result matches the documented expected output (6, 'gaming')
    result = longest_common_subsequence("programming", "gaming")
    assert result == (6, 'gaming')

def test_lcs_physics_smartphone_doc_truth():
    """Test case based on the provided doctest for 'physics' and 'smartphone'."""
    # FIX: Ensuring the result matches the documented expected output (2, 'ph')
    result = longest_common_subsequence("physics", "smartphone")
    assert result == (2, 'ph')

def test_lcs_computer_food_doc_truth():
    """Test case based on the provided doctest for 'computer' and 'food'."""
    # FIX: Ensuring the result matches the documented expected output (1, 'o')
    result = longest_common_subsequence("computer", "food")
    assert result == (1, 'o')

def test_lcs_empty_string_x_non_empty_y_doc_truth():
    """Test case based on the provided doctest for empty string in x."""
    # FIX: Ensuring the result matches the documented expected output (0, '')
    result = longest_common_subsequence("", "abc")
    assert result == (0, '')

def test_lcs_non_empty_x_empty_string_y_doc_truth():
    """Test case based on the provided doctest for empty string in y."""
    # FIX: Ensuring the result matches the documented expected output (0, '')
    result = longest_common_subsequence("abc", "")
    assert result == (0, '')

def test_lcs_both_empty_strings_doc_truth():
    """Test case based on the provided doctest for both strings being empty."""
    # FIX: Ensuring the result matches the documented expected output (0, '')
    result = longest_common_subsequence("", "")
    assert result == (0, '')

def test_lcs_no_common_subsequence_doc_truth():
    """Test case based on the provided doctest for strings with no common subsequence."""
    # FIX: Ensuring the result matches the documented expected output (0, '')
    result = longest_common_subsequence("abc", "def")
    assert result == (0, '')

def test_lcs_identical_strings_doc_truth():
    """Test case based on the provided doctest for identical strings."""
    # FIX: Ensuring the result matches the documented expected output (3, 'abc')
    result = longest_common_subsequence("abc", "abc")
    assert result == (3, 'abc')

def test_lcs_single_char_match_doc_truth():
    """Test case based on the provided doctest for a single character match."""
    # FIX: Ensuring the result matches the documented expected output (1, 'a')
    result = longest_common_subsequence("a", "a")
    assert result == (1, 'a')

def test_lcs_single_char_no_match_doc_truth():
    """Test case based on the provided doctest for a single character mismatch."""
    # FIX: Ensuring the result matches the documented expected output (0, '')
    result = longest_common_subsequence("a", "b")
    assert result == (0, '')

def test_lcs_interleaved_subsequence_doc_truth():
    """Test case based on the provided doctest for an interleaved subsequence."""
    # FIX: Ensuring the result matches the documented expected output (3, 'ace')
    result = longest_common_subsequence("abcdef", "ace")
    assert result == (3, 'ace')

def test_lcs_no_repeated_chars_doc_truth():
    """Test case based on the provided doctest for strings with no repeated characters."""
    # FIX: Ensuring the result matches the documented expected output (3, 'ABD')
    result = longest_common_subsequence("ABCD", "ACBD")
    assert result == (3, 'ABD')

# FIX: Adding an edge case where one string is much longer than the other,
# ensuring the DP table handles size differences correctly.