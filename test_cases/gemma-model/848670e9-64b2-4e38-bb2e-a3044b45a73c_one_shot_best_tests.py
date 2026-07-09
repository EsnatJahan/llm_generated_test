import pytest
from source_module import ladder_length, word_range

def test_ladder_length_example_case():
    """Tests the provided example case from the docstring."""
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    # Expected path: hit -> hot -> dot -> dog -> cog (Length 5)
    assert ladder_length(begin_word, end_word, word_list) == 5

def test_ladder_length_direct_one_step():
    """Tests the case where words differ by exactly one letter (length 1)."""
    begin_word = "hit"
    end_word = "hot"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    assert ladder_length(begin_word, end_word, word_list) == 1

def test_ladder_length_identical_words():
    """Tests the edge case where begin_word equals end_word (length 0)."""
    begin_word = "test"
    end_word = "test"
    word_list = {"a", "b"}
    assert ladder_length(begin_word, end_word, word_list) == 0

def test_ladder_length_no_path_exists():
    """Tests the case where no transformation sequence exists."""
    begin_word = "hit"
    end_word = "cog"
    # Missing 'cog' from word_list
    word_list = {"hot", "dot", "dog", "lot"}
    assert ladder_length(begin_word, end_word, word_list) == -1

def test_ladder_length_word_list_too_small():
    """Tests case where the word list is insufficient."""
    begin_word = "abc"
    end_word = "xyz"
    word_list = {"abd"}
    assert ladder_length(begin_word, end_word, word_list) == -1

def test_ladder_length_different_lengths():
    """Tests the case where word lengths differ (should return -1)."""
    begin_word = "a"
    end_word = "abc"
    word_list = {"b"}
    assert ladder_length(begin_word, end_word, word_list) == -1

def test_ladder_length_path_requires_word_list_removal():
    """Tests a scenario where a word must be used and removed from the list."""
    begin_word = "a"
    end_word = "c"
    word_list = {"b"}
    # Path: a -> b -> c (Length 2)
    assert ladder_length(begin_word, end_word, word_list) == 2

def test_word_range_single_letter_change():
    """Tests word_range when only one letter needs changing."""
    word = "cat"
    # Check if 'bat' is generated
    generated_words = list(word_range(word))
    assert "bat" in generated_words
    assert "cot" in generated_words
    assert "cbt" in generated_words

def test_word_range_all_letters_changed():
    """Tests word_range to ensure all possible single-letter changes are generated."""
    word = "a"
    generated_words = list(word_range(word))
    # Should generate 25 words (26 letters - 1 original letter)
    assert len(generated_words) == 25
    assert "b" in generated_words
    assert "z" in generated_words

def test_word_range_longer_word():
    """Tests word_range with a longer word."""
    word = "abc"
    generated_words = list(word_range(word))
    # Length 3. For each position (3), 25 choices. 3 * 25 = 75
    assert len(generated_words) == 75
    assert "xbc" in generated_words
    assert "abc" not in generated_words # Should not generate the original word

def test_word_range_empty_word():
    """Tests word_range behavior for an empty string (edge case)."""
    word = ""
    generated_words = list(word_range(word))
    # len(word) is 0, range(

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import ladder_length, word_range

def test_ladder_length_example_case():
    """
    Test the example case provided in the docstring:
    begin_word = "hit", end_word = "cog", word_list = ["hot","dot","dog","lot","log"]
    Expected shortest transformation length is 5 ("hit" -> "hot" -> "dot" -> "dog" -> "cog").
    """
    begin_word = "hit"
    end_word = "cog"
    # Note: word_list is modified inside ladder_length, so we pass a copy or ensure the function handles mutation correctly.
    # Since word_list is a set, we pass a list/set representation.
    word_list = {"hot", "dot", "dog", "lot", "log"}
    
    # The expected length is 5 (4 transformations + 1 for the start word, or 5 words in sequence)
    # The function returns the length of the sequence, which is the number of steps/words - 1, or number of words.
    # Example: hit -> hot -> dot -> dog -> cog (5 words) -> length 5.
    expected_length = 5
    
    result = ladder_length(begin_word, end_word, word_list)
    assert result == expected_length

def test_ladder_length_no_path_exists():
    """
    Test case where no transformation sequence exists.
    begin_word = "hit", end_word = "cog", word_list = ["hot","dot","dog","lot","log", "tar"] (missing "cog")
    """
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log"} # Missing "cog"
    
    result = ladder_length(begin_word, end_word, word_list)
    assert result == -1

def test_ladder_length_path_requires_word_list_removal():
    """
    Test a scenario where the path requires consuming words from the word_list correctly.
    This tests the core BFS/set reduction logic.
    """
    begin_word = "hit"
    end_word = "cog"
    word_list = {"hot", "dot", "dog", "lot", "log"}
    
    # If we test a path that exists, it should pass.
    result = ladder_length(begin_word, end_word, word_list)
    assert result == 5

def test_ladder_length_identical_words():
    """
    Test the edge case where begin_word equals end_word. Should return 0.
    """
    begin_word = "word"
    end_word = "word"
    word_list = {"a", "b"}
    
    result = ladder_length(begin_word, end_word, word_list)
    assert result == 0

def test_ladder_length_direct_one_step():
    """
    Test the edge case where begin_word and end_word differ by exactly one character. Should return 1.
    """
    begin_word = "hit"
    end_word = "hot"
    word_list = {"lot", "dot"}
    
    result = ladder_length(begin_word, end_word, word_list)
    assert result == 1

def test_ladder_length_different_lengths():
    """
    Test the constraint check: words must have the same length. Should return -1.
    """
    begin_word = "cat"
    end_word = "cats"
    word_list = {"car", "dog"}
    
    result = ladder_length(begin_word, end_word, word_list)
    assert result == -1

def test_ladder_length_word_list_too_small():
    """
    Test case where the word list is too small to bridge the gap, even if a path seems plausible.
    """
    begin_word = "abc"
    end_word = "xyz"
    word_list = {"abd"} # Only one intermediate word possible
    
    result = ladder_length(begin_word, end_word, word_list)
    assert result == -1