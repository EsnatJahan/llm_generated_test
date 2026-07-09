import pytest
from source_module import prefix_function, longest_prefix

def test_prefix_function_example_aabcdaabc():
    """Tests prefix_function with the example string 'aabcdaabc'."""
    input_str = "aabcdaabc"
    expected = [0, 1, 0, 0, 0, 1, 2, 3, 4]
    assert prefix_function(input_str) == expected

def test_prefix_function_example_asdasdad():
    """Tests prefix_function with the example string 'asdasdad'."""
    input_str = "asdasdad"
    expected = [0, 0, 0, 1, 2, 3, 4, 0]
    assert prefix_function(input_str) == expected

def test_prefix_function_single_character():
    """Tests prefix_function with a single character string."""
    input_str = "a"
    expected = [0]
    assert prefix_function(input_str) == expected

def test_prefix_function_all_same_chars():
    """Tests prefix_function with a string of identical characters."""
    input_str = "aaaaa"
    # Expected: [0, 1, 2, 3, 4]
    expected = [0, 1, 2, 3, 4]
    assert prefix_function(input_str) == expected

def test_prefix_function_no_overlap():
    """Tests prefix_function where no proper prefix is a suffix (e.g., 'abcde')."""
    input_str = "abcde"
    # Expected: [0, 0, 0, 0, 0]
    expected = [0, 0, 0, 0, 0]
    assert prefix_function(input_str) == expected

def test_prefix_function_no_overlap_with_suffix_at_end():
    """Tests prefix_function where only the first character matches (e.g., 'abac')."""
    input_str = "abac"
    # i=0: 0
    # i=1 ('b'): 0
    # i=2 ('a'): 1 (prefix 'a' matches suffix 'a')
    # i=3 ('c'): 0
    # Expected: [0, 0, 1, 0]
    expected = [0, 0, 1, 0]
    assert prefix_function(input_str) == expected

def test_longest_prefix_example_aabcdaabc():
    """Tests longest_prefix with the example string 'aabcdaabc'."""
    # Known correct value: 4
    assert longest_prefix("aabcdaabc") == 4

def test_longest_prefix_example_asdasdad():
    """Tests longest_prefix with the example string 'asdasdad'."""
    # Known correct value: 4
    assert longest_prefix("asdasdad") == 4

def test_longest_prefix_example_abcab():
    """Tests longest_prefix with the example string 'abcab'."""
    # Known correct value: 2
    assert longest_prefix("abcab") == 2

def test_longest_prefix_edge_case_empty_string():
    """Tests longest_prefix with an empty string (should handle gracefully, prefix_function handles len=0)."""
    # prefix_function("") returns [], max([]) raises ValueError.
    # However, the implementation starts range(1, 0) which is empty, returns []. max([]) fails.
    # Let's check behavior based on implementation:
    # prefix_function("") -> []
    # longest_prefix("") -> max([]) -> ValueError
    with pytest.raises(ValueError):
        longest_prefix("")

def test_longest_prefix_edge_case_single_char():
    """Tests longest_prefix with a single character string."""
    # prefix_function("a") -> [0]
    # longest_prefix("a") -> max([0]) -> 0
    assert longest_prefix("a") == 0

def test_longest_prefix_edge_case_no_match():
    """Tests longest_prefix with a string where no prefix matches a suffix (e.g., 'abcdef')."""
    # prefix_function("abcdef") -> [0, 0, 0, 0, 0, 0]
    # longest_prefix("abcdef") ->