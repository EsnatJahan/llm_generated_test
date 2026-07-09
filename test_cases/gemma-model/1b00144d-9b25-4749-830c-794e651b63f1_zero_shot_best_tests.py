import collections
import pytest
from source_module import WordDictionary, WordDictionary2

class TestWordDictionary:
    """Tests for the WordDictionary class."""

    def test_initialization(self):
        """Tests if WordDictionary initializes correctly with an empty root node."""
        wd = WordDictionary()
        # We can't directly inspect self.root structure easily without deeper access,
        # but we can check if the structure is initialized as expected (e.g., root exists)
        assert isinstance(wd.root, type(WordDictionary.TrieNode("")))

    def test_add_word_and_search_exact_match(self):
        """Tests adding a word and searching for that exact word."""
        wd = WordDictionary()
        word_to_add = "apple"
        wd.add_word(word_to_add)
        assert wd.search(word_to_add) is True

    def test_add_word_and_search_non_existent_word(self):
        """Tests searching for a word that was not added."""
        wd = WordDictionary()
        wd.add_word("hello")
        assert wd.search("world") is False

    def test_add_multiple_words(self):
        """Tests adding multiple words and searching for one of them."""
        wd = WordDictionary()
        wd.add_word("cat")
        wd.add_word("dog")
        wd.add_word("car")
        assert wd.search("cat") is True
        assert wd.search("dog") is True
        assert wd.search("car") is True
        assert wd.search("cattle") is False

    def test_search_with_regex_dot_match_simple(self):
        """Tests searching with a single '.' wildcard matching any single letter."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")
        wd.add_word("mad")

        # search("bad") -> true
        assert wd.search("bad") is True

        # search(".ad") -> true (matches bad)
        assert wd.search(".ad") is True

        # search("mad") -> true
        assert wd.search("mad") is True

        # search("pad") -> false (p != b, a == a, d != d) -> Wait, 'd' == 'd'. Let's re-evaluate.
        # "pad" vs "bad": p!=b. Fails immediately.
        assert wd.search("pad") is False

    def test_search_with_regex_dot_match_multiple(self):
        """Tests searching with multiple '.' wildcards."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")
        wd.add_word("mad")

        # search("b..") -> true (matches bad or dad)
        assert wd.search("b..") is True

        # search("d.d") -> true (matches dad)
        assert wd.search("d.d") is True

        # search("m.d") -> true (matches mad)
        assert wd.search("m.d") is True

        # search("b.d") -> false (only matches bad if the second letter is 'a', but 'b.d' requires second letter to be 'a')
        # "bad": b, a, d. "b.d" matches if second char is 'a'.
        assert wd.search("b.d") is True

        # search("b.x") where x is not 'a' or 'd'
        assert wd.search("b.x") is False

    def test_search_with_regex_dot_match_failure(self):
        """Tests searching where the regex pattern does not match any word."""
        wd = WordDictionary()
        wd.add_word("cat")

        # search("c.t") -> true (matches cat)
        assert wd.search("c.t") is True

        # search("c.r") -> false
        assert wd.search("c.r") is False

        # search("x.y") -> false
        assert wd.search("x.y") is False

    def test_search_empty_word(self):
        """Tests searching with an empty string."""
        wd = WordDictionary()
        wd.add_word("a")
        # Based on implementation: if word is empty, it returns False
        assert wd.search

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import patch
from source_module import WordDictionary, WordDictionary2

class TestWordDictionary:
    """Tests for the WordDictionary class."""

    def test_initialization(self):
        """Test that WordDictionary initializes correctly with a root node."""
        wd = WordDictionary()
        # We check if the root node exists and has no children initially
        assert wd.root is not None
        assert wd.root.children == {}
        assert wd.root.is_terminal is False

    def test_add_word_and_search_exact_match(self):
        """Test adding a word and searching for the exact word."""
        wd = WordDictionary()
        wd.add_word("word")
        assert wd.search("word") is True

    def test_add_word_and_search_non_existent_word(self):
        """Test adding a word and searching for a word that is not present."""
        wd = WordDictionary()
        wd.add_word("word")
        assert wd.search("wor") is False
        assert wd.search("wordx") is False

    def test_add_multiple_words(self):
        """Test adding multiple words and searching for one of them."""
        wd = WordDictionary()
        wd.add_word("apple")
        wd.add_word("apply")
        wd.add_word("app")
        assert wd.search("apple") is True
        assert wd.search("apply") is True
        assert wd.search("app") is True
        assert wd.search("appl") is False

    # FIX: This test specifically targets the logic for handling the '.' character when it is the last character.
    def test_search_with_regex_dot_match_last_char(self):
        """Test search where '.' is the last character, matching any word ending at that prefix."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")
        wd.add_word("mad")

        # Search for ".d" should match "bad" or "dad"
        assert wd.search(".d") is True
        # Search for ".a" should match "bad" or "mad"
        assert wd.search(".a") is True
        # Search for "." should match any word (if we assume the implementation handles this)
        # Based on the code: if letter == ".", and i == len(word) - 1, it checks if any child is terminal.
        assert wd.search(".") is False # Since no word is just "."

    # FIX: This test targets the recursive branching logic for '.' when it is not the last character.
    def test_search_with_regex_dot_match_recursive_true(self):
        """Test search where '.' allows branching and finds a match recursively."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")
        wd.add_word("mad")

        # Search for "b.d" should match "bad"
        assert wd.search("b.d") is True
        # Search for "m.d" should match "mad"
        assert wd.search("m.d") is True
        # Search for "d.d" should fail
        assert wd.search("d.d") is False

    # FIX: This test targets the failure case when a required letter does not exist in the Trie.
    def test_search_with_regex_dot_match_failure(self):
        """Test search where a required letter does not exist in the Trie."""
        wd = WordDictionary()
        wd.add_word("word")

        # Search for "worx" (x doesn't exist)
        assert wd.search("worx") is False
        # Search for "w.r" (r doesn't exist)
        assert wd.search("w.r") is False
        # Search for "w.x" (x doesn't exist)
        assert wd.search("w.x") is False

    # FIX: This test targets the case where the search word is empty.
    def test_search_empty_word(self):
        """Test searching with an empty word."""
        wd = WordDictionary()
        # The logic starts by setting cur = self.root. If word is "", the loop doesn't run, and it returns cur.is_terminal (False).
        assert wd.search("") is False

    # FIX: This test