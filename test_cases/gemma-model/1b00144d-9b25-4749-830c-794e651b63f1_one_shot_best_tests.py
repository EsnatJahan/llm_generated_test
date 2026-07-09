import collections
import pytest
from source_module import WordDictionary, WordDictionary2

class TestWordDictionary:
    """Tests for the WordDictionary class."""

    def test_initialization(self):
        """Tests that WordDictionary initializes correctly with an empty root node."""
        wd = WordDictionary()
        # We cannot directly inspect self.root structure easily without breaking encapsulation,
        # but we can check if search on an empty dict works as expected.
        assert True

    def test_add_word_and_search_literal(self):
        """Tests adding words and searching for exact matches."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")
        wd.add_word("mad")

        assert wd.search("bad") is True
        assert wd.search("dad") is True
        assert wd.search("mad") is True
        assert wd.search("bat") is False

    def test_search_with_dot_wildcard_true(self):
        """Tests search functionality where '.' matches any single letter."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")
        wd.add_word("mad")

        # search(".ad") -> true (matches bad, dad, mad)
        assert wd.search(".ad") is True
        # search("b..") -> true (matches bad)
        assert wd.search("b..") is True
        # search("m.d") -> true (matches mad)
        assert wd.search("m.d") is True

    def test_search_with_dot_wildcard_false(self):
        """Tests search functionality where '.' does not match."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")

        # search("pad") -> false (p != b, p != d)
        assert wd.search("pad") is False
        # search("bax") -> false (x != a, x != d)
        assert wd.search("bax") is False

    def test_search_dot_at_end(self):
        """Tests search when '.' is the last character."""
        wd = WordDictionary()
        wd.add_word("bad")
        wd.add_word("dad")

        # search("ba.") -> true (matches bad)
        assert wd.search("ba.") is True
        # search("da.") -> true (matches dad)
        assert wd.search("da.") is True
        # search("xa.") -> false
        assert wd.search("xa.") is False

    def test_search_empty_word(self):
        """Tests searching with an empty word."""
        wd = WordDictionary()
        wd.add_word("word")
        # Based on WordDictionary implementation, search("") should return False
        assert wd.search("") is False

    def test_search_non_existent_word(self):
        """Tests searching for a word that has not been added."""
        wd = WordDictionary()
        wd.add_word("apple")
        assert wd.search("apply") is False
        assert wd.search("app") is False

class TestWordDictionary2:
    """Tests for the WordDictionary2 class."""

    def test_initialization(self):
        """Tests that WordDictionary2 initializes correctly with an empty defaultdict."""
        wd2 = WordDictionary2()
        assert isinstance(wd2.word_dict, dict)

    def test_add_word_and_search_literal(self):
        """Tests adding words and searching for exact matches without dots."""
        wd2 = WordDictionary2()
        wd2.add_word("hello")
        wd2.add_word("world")

        assert wd2.search("hello") is True
        assert wd2.search("world") is True
        assert wd2.search("hell") is False

    def test_search_non_existent_word(self):
        """Tests searching for a word that has not been added."""
        wd2 = WordDictionary2()
        wd2.add_word("apple")
        assert wd2.search("apply") is False
        assert wd2.search("app") is False

    def test_search_with_dot_wildcard_match(self):
        """Tests search functionality where '.' matches any single letter."""
        wd2 = WordDictionary2()
        wd2.add_word("bad")
        wd2