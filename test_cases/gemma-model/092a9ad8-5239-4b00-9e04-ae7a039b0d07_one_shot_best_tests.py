import pytest
from source_module import backtrack, word_ladder
import string

def test_backtrack_known_case_hit_to_cog():
    """Tests backtrack with the known successful path for 'hit' to 'cog'."""
    word_set = {"hot", "dot", "dog", "lot", "log", "cog"}
    expected = ['hit', 'hot', 'dot', 'lot', 'log', 'cog']
    result = backtrack("hit", ["hit"], "cog", word_set)
    assert result == expected

def test_backtrack_known_case_hit_to_cog_failure():
    """Tests backtrack when no path exists for 'hit' to 'cog' (missing 'cog')."""
    word_set = {"hot", "dot", "dog", "lot", "log"}
    expected = []
    result = backtrack("hit", ["hit"], "cog", word_set)
    assert result == expected

def test_backtrack_known_case_lead_to_gold():
    """Tests backtrack with the known successful path for 'lead' to 'gold'."""
    word_set = {"load", "goad", "gold", "lead", "lord"}
    expected = ['lead', 'lead', 'load', 'goad', 'gold']
    result = backtrack("lead", ["lead"], "gold", word_set)
    assert result == expected

def test_backtrack_known_case_game_to_code():
    """Tests backtrack with the known successful path for 'game' to 'code'."""
    word_set = {"came", "cage", "code", "cade", "gave"}
    expected = ['game', 'came', 'cade', 'code']
    result = backtrack("game", ["game"], "code", word_set)
    assert result == expected

def test_word_ladder_known_case_hit_to_cog():
    """Tests word_ladder with the known successful case."""
    begin_word = "hit"
    end_word = "cog"
    word_set = {"hot", "dot", "dog", "lot", "log", "cog"}
    expected = ['hit', 'hot', 'dot', 'lot', 'log', 'cog']
    result = word_ladder(begin_word, end_word, word_set)
    assert result == expected

def test_word_ladder_known_case_hit_to_cog_failure():
    """Tests word_ladder when no path exists for 'hit' to 'cog'."""
    begin_word = "hit"
    end_word = "cog"
    word_set = {"hot", "dot", "dog", "lot", "log"}
    expected = []
    result = word_ladder(begin_word, end_word, word_set)
    assert result == expected

def test_word_ladder_known_case_lead_to_gold():
    """Tests word_ladder with the known successful case for 'lead' to 'gold'."""
    begin_word = "lead"
    end_word = "gold"
    word_set = {"load", "goad", "gold", "lead", "lord"}
    expected = ['lead', 'lead', 'load', 'goad', 'gold']
    result = word_ladder(begin_word, end_word, word_set)
    assert result == expected

def test_word_ladder_known_case_game_to_code():
    """Tests word_ladder with the known successful case for 'game' to 'code'."""
    begin_word = "game"
    end_word = "code"
    word_set = {"came", "cage", "code", "cade", "gave"}
    expected = ['game', 'came', 'cade', 'code']
    result = word_ladder(begin_word, end_word, word_set)
    assert result == expected

def test_word_ladder_edge_case_end_word_not_in_set():
    """Tests word_ladder when the end_word is not in the word_set."""
    begin_word = "hit"
    end_word = "zebra"
    word_set = {"hot", "dot", "dog"}
    expected = []
    result = word_ladder(begin_word, end_word, word_set)
    assert result == expected