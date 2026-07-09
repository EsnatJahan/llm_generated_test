import pytest
from source_module import ladder_length, word_range

def test_ladder_length_example():
    """
    Tests the example provided in the docstring: hit -> hot -> dot -> dog -> cog, length 5.
    """
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    # Note: word_list is modified inside ladder_length, so we pass a copy if needed,
    # but for this test, we rely on the function consuming the list.
    assert ladder_length(begin_word, end_word, word_list) == 5

def test_ladder_length_direct_one_step():
    """
    Tests the case where begin_word and end_word differ by exactly one character.
    """
    begin_word = "hit"
    end_word = "hot"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    assert ladder_length(begin_word, end_word, word_list) == 1

def test_ladder_length_identical_words():
    """
    Tests the edge case where begin_word and end_word are the same.
    """
    begin_word = "word"
    end_word = "word"
    word_list = {"a", "b"}
    assert ladder_length(begin_word, end_word, word_list) == 0

def test_ladder_length_no_path_exists():
    """
    Tests the case where no transformation sequence exists.
    """
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log"} # Missing 'cog'
    assert ladder_length(begin_word, end_word, word_list) == -1

def test_ladder_length_different_lengths():
    """
    Tests the case where begin_word and end_word have different lengths.
    """
    begin_word = "cat"
    end_word = "cats"
    word_list = {"cats", "hat", "hats"}
    assert ladder_length(begin_word, end_word, word_list) == -1

def test_ladder_length_path_exists_with_intermediate_words():
    """
    Tests a shorter path scenario.
    hit -> hot -> dot (if dot was end_word)
    """
    begin_word = "hit"
    end_word = "dot"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    # hit -> hot -> dot (Length 2)
    assert ladder_length(begin_word, end_word, word_list) == 2

def test_ladder_length_path_requires_many_steps():
    """
    Tests a longer path scenario.
    """
    begin_word = "a"
    end_word = "z"
    word_list = {"b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y"}
    # This setup is unlikely to succeed unless the word list is very dense,
    # but we test the mechanism for a possible path.
    # Since we don't have a full path, we test a simple chain.
    begin_word = "abc"
    end_word = "xyz"
    word_list = {"abd", "bcd", "cde", "def", "efg", "fgh", "ghj", "jkl", "klm", "mno", "nop", "opq", "pqr", "qrs", "rst", "stu", "tuv", "uvw", "vwx", "wxy"}
    # This is complex to verify manually, but we ensure the BFS structure handles it.
    # For simplicity, we use a known solvable small case if possible, otherwise rely on the structure.
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log", "cog"}
    # hit -> hot -> dot -> dog ->

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import ladder_length, word_range

def test_ladder_length_example():
    """
    Test the example provided in the docstring: hit -> hot -> dot -> dog -> cog (length 5).
    This tests a standard successful path finding.
    """
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    # The expected length is 5: hit -> hot (1) -> dot (2) -> dog (3) -> cog (4) -> ??? Wait, the example says length 5.
    # hit -> hot (1) -> dot (2) -> dog (3) -> cog (4). If cog is reached, length is 4.
    # Let's re-read the example: "hit" -> "hot" -> "dot" -> "dog" -> "cog", return its length 5.
    # Length is the number of words in the sequence. 5 words means 4 transformations.
    # hit (0) -> hot (1) -> dot (2) -> dog (3) -> cog (4). This is 5 words, length 5.
    assert ladder_length(begin_word, end_word, word_list) == 5

def test_ladder_length_direct_one_step():
    """
    Test the case where begin_word and end_word differ by exactly one character.
    This should return 1 according to the initial check in ladder_length.
    """
    begin_word = "hit"
    end_word = "hot"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    assert ladder_length(begin_word, end_word, word_list) == 1

def test_ladder_length_identical_words():
    """
    Test the edge case where begin_word and end_word are the same.
    This should return 0.
    """
    begin_word = "word"
    end_word = "word"
    word_list = {"a", "b"}
    assert ladder_length(begin_word, end_word, word_list) == 0

def test_ladder_length_no_path_exists():
    """
    Test the case where no transformation sequence exists.
    This tests the return -1 condition when the BFS exhausts possibilities.
    """
    begin_word = "hit"
    end_word = "cog"
    # Remove 'cog' from the list to ensure no path exists
    word_list = {"hot", "dot", "dog", "lot", "log"}
    # We must ensure 'cog' is not in the list if we want to test failure, 
    # but the logic relies on checking if end_word is reachable via word_list.
    # If we use the original list, it should pass. Let's create a list where 'cog' is missing.
    word_list_no_path = {"hot", "dot", "dog", "lot", "log"}
    assert ladder_length(begin_word, end_word, word_list_no_path) == -1

def test_ladder_length_different_lengths():
    """
    Test the initial check for different word lengths, which should return -1.
    """
    begin_word = "a"
    end_word = "abc"
    word_list = {"b"}
    assert ladder_length(begin_word, end_word, word_list) == -1

def test_ladder_length_path_exists_with_intermediate_words():
    """
    Test a successful path where intermediate words are required.
    This specifically targets the main BFS loop logic and word_list modification.
    """
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    # Expected path: hit -> hot -> dot -> dog -> cog (Length 5)
    assert ladder_length(begin_word, end_word, word_list) == 5

def test_ladder_length_path_requires_many_steps():
    """
    Test a longer path scenario to ensure the BFS depth and set management works correctly.
    We construct a scenario where the path is longer than the example.
    """
    begin_word = "a"