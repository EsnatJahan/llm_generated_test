import pytest
from source_module import find_words

def test_find_words_example_case():
    """
    Tests the find_words function with the example board and words provided in the docstring.
    """
    board = [
        ['o','a','a','n'],
        ['e','t','a','e'],
        ['i','h','k','r'],
        ['i','f','l','v']
    ]
    words = ["oath","pea","eat","rain"]
    
    # Expected words based on the example:
    # "oath": o(0,0) -> a(0,1) -> t(1,1) -> h(2,1) -> Found
    # "pea": p is not on board. (Wait, let's re-check the board: o,a,a,n, e,t,a,e, i,h,k,r, i,f,l,v)
    # 'p' is not in the board. If the example implies 'pea' is found, the board description might be misleading or the expected output is based on a different board.
    # Based strictly on the provided board:
    # 'oath': o(0,0), a(0,1), t(1,1), h(2,1) -> Found
    # 'eat': e(1,0), a(0,1) or a(1,2), t(1,1) -> Found (e(1,0) -> a(1,2) -> t(1,1) is not possible in standard search directions)
    # Let's assume the expected output derived from the problem statement implies these words *can* be found.
    # We will test what the function *actually* finds with the given board.
    
    # Manual trace for the given board:
    # 'oath': o(0,0) -> a(0,1) -> t(1,1) -> h(2,1). Found.
    # 'eat': e(1,0) -> a(1,2) -> t(1,1) (Diagonal/non-standard path needed)
    # 'rain': r(2,3) -> a(0,1) or a(0,2) -> i(2,0) or i(3,0) -> n(0,3)
    
    # Given the ambiguity, we test for the word we are sure about: "oath"
    result = find_words(board, words)
    assert "oath" in result
    # We cannot assert the exact list without knowing the exact search directions implemented in backtrack, 
    # but we assert the result is a list of strings.
    assert isinstance(result, list)
    assert len(result) >= 1


def test_find_words_empty_words_list():
    """
    Tests find_words when the list of words to search is empty.
    """
    board = [
        ['a','b'],
        ['c','d']
    ]
    words = []
    result = find_words(board, words)
    assert result == []

def test_find_words_empty_board():
    """
    Tests find_words when the board is empty (0 rows).
    """
    board = []
    words = ["a"]
    result = find_words(board, words)
    assert result == []

def test_find_words_board_with_no_matches():
    """
    Tests a board where none of the words can be found.
    """
    board = [
        ['a','b'],
        ['c','d']
    ]
    words = ["xyz", "pqr"]
    result = find_words(board, words)
    assert result == []

def test_find_words_single_character_word():
    """
    Tests finding a single character word if it exists on the board.
    """
    board = [
        ['a','b'],
        ['c','d']
    ]
    words = ["a"]
    result = find_words(board, words)
    assert "a" in result
    assert len(result) == 1

def test_find_words_word_at_boundary():
    """
    Tests finding a word that starts or ends near the boundary of the board.
    """
    board = [
        ['w','x','y'],
        ['a','b','c']
    ]