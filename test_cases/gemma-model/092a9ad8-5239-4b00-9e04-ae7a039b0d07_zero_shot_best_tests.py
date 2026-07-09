import string
import pytest
from source_module import backtrack, word_ladder

def test_backtrack_successful_path_hit_to_cog():
    """Tests backtrack with a known successful path from 'hit' to 'cog'."""
    # Known correct output from documentation
    expected = ['hit', 'hot', 'dot', 'lot', 'log', 'cog']
    result = backtrack("hit", ["hit"], "cog", {"hot", "dot", "dog", "lot", "log", "cog"})
    assert result == expected

def test_backtrack_no_path_hit_to_cog_missing_cog():
    """Tests backtrack when no path exists from 'hit' to 'cog' because 'cog' is missing."""
    # Known correct output from documentation
    expected = []
    result = backtrack("hit", ["hit"], "cog", {"hot", "dot", "dog", "lot", "log"})
    assert result == expected

def test_backtrack_successful_path_lead_to_gold():
    """Tests backtrack with a known successful path from 'lead' to 'gold'."""
    # Known correct output from documentation
    expected = ['lead', 'lead', 'load', 'goad', 'gold']
    result = backtrack("lead", ["lead"], "gold", {"load", "goad", "gold", "lead", "lord"})
    assert result == expected

def test_backtrack_successful_path_game_to_code():
    """Tests backtrack with a known successful path from 'game' to 'code'."""
    # Known correct output from documentation
    expected = ['game', 'came', 'cade', 'code']
    result = backtrack("game", ["game"], "code", {"came", "cage", "code", "cade", "gave"})
    assert result == expected

def test_backtrack_no_path_failure():
    """Tests backtrack when no transformation path is possible."""
    # Test case where the end word is not reachable
    result = backtrack("cat", ["cat"], "dog", {"dog", "bat"})
    assert result == []

def test_word_ladder_successful_case_hit_to_cog():
    """Tests word_ladder with the standard successful example."""
    # Known correct output from documentation
    expected = ['hit', 'hot', 'dot', 'lot', 'log', 'cog']
    result = word_ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
    assert result == expected

def test_word_ladder_failure_case_hit_to_cog_missing_cog():
    """Tests word_ladder when the end word is not in the word set."""
    # Known correct output from documentation
    expected = []
    result = word_ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log"])
    assert result == expected

def test_word_ladder_successful_case_lead_to_gold():
    """Tests word_ladder with the lead to gold example."""
    # Known correct output from documentation
    expected = ['lead', 'lead', 'load', 'goad', 'gold']
    result = word_ladder("lead", "gold", ["load", "goad", "gold", "lead", "lord"])
    assert result == expected

def test_word_ladder_successful_case_game_to_code():
    """Tests word_ladder with the game to code example."""
    # Known correct output from documentation
    expected = ['game', 'came', 'cade', 'code']
    result = word_ladder("game", "code", ["came", "cage", "code", "cade", "gave"])
    assert result == expected

def test_word_ladder_failure_case_no_connection():
    """Tests word_ladder where no path exists between begin_word and end_word."""
    # Test case where begin_word and end_word are far apart or disconnected
    result = word_ladder("apple", "zebra", ["apply", "apple", "zebra"])
    assert result == []

def test_word_ladder_failure_case_end_word_missing():
    """Tests word_ladder when the end_word is not present in the word set."""
    result = word_ladder("a", "z", ["a", "b", "c"])
    assert result == []