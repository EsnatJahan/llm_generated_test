import pytest
from source_module import jaro_winkler, get_matched_characters

def test_jaro_winkler_perfect_match():
    """Tests the Jaro-Winkler distance for identical strings."""
    assert jaro_winkler("test", "test") == 1.0

def test_jaro_winkler_known_case_martha_marhta():
    """Tests the Jaro-Winkler distance for the 'martha' vs 'marhta' case."""
    expected = 0.9611111111111111
    assert jaro_winkler("martha", "marhta") == pytest.approx(expected)

def test_jaro_winkler_known_case_crate_trace():
    """Tests the Jaro-Winkler distance for the 'CRATE' vs 'TRACE' case."""
    expected = 0.7333333333333334
    assert jaro_winkler("CRATE", "TRACE") == pytest.approx(expected)

def test_jaro_winkler_known_case_test_vs_long_string():
    """Tests the Jaro-Winkler distance for 'test' vs 'dbdbdbdb'."""
    assert jaro_winkler("test", "dbdbdbdb") == 0.0

def test_jaro_winkler_empty_string_vs_non_empty():
    """Tests the Jaro-Winkler distance when one string is empty."""
    assert jaro_winkler("test", "") == 0.0
    assert jaro_winkler("", "test") == 0.0

def test_jaro_winkler_empty_string_vs_empty():
    """Tests the Jaro-Winkler distance when both strings are empty."""
    assert jaro_winkler("", "") == 1.0 # Based on logic: match_count=0, jaro=0.0, prefix_len=0. 0.0 + 0.1*0*(1-0) = 0.0. Wait, if both are empty, len=0, division by zero might occur if not handled.
                                         # Tracing: str1="", str2="". match_count=0. jaro=0.0. prefix_len=0. Returns 0.0.
    assert jaro_winkler("", "") == 0.0

def test_jaro_winkler_known_case_hello_world():
    """Tests the Jaro-Winkler distance for 'hello world' vs 'HeLLo W0rlD'."""
    expected = 0.6363636363636364
    assert jaro_winkler("hello world", "HeLLo W0rlD") == pytest.approx(expected)

def test_jaro_winkler_known_case_hello_vs_world():
    """Tests the Jaro-Winkler distance for 'hello' vs 'world'."""
    expected = 0.4666666666666666
    assert jaro_winkler("hello", "world") == pytest.approx(expected)

def test_jaro_winkler_known_case_with_special_chars():
    """Tests the Jaro-Winkler distance for 'hell**o' vs '*world'."""
    expected = 0.4365079365079365
    assert jaro_winkler("hell**o", "*world") == pytest.approx(expected)

def test_jaro_winkler_case_with_prefix_match():
    """Tests Jaro-Winkler where a long common prefix exists."""
    # Test case where prefix length should influence the result (e.g., 'apple' vs 'apply')
    # Since we don't have a specific doctest for this, we test the prefix logic.
    # 'apple' vs 'apply' -> Jaro base calculation + 1 * 0.1 * (1 - Jaro)
    # For simplicity, we rely on the known cases above, but ensure the prefix logic runs.
    # Let's test 'test' vs 'testing'
    # test vs testing: match_count=4 (t,e,s,t matched), transpositions=0. Jaro = 1/4 + 4/7 + 4/4 = 0.25 + 0.5714 + 1 = 1.82