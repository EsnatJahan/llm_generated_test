import collections
import pytest
from source_module import Trie, TrieNode

def test_trie_initialization():
    """Test that a Trie is initialized correctly with a root node."""
    trie = Trie()
    # We can check if the root exists, although direct access is internal,
    # we test functionality through subsequent operations.
    assert isinstance(trie.root, TrieNode)
    assert trie.root.children == {}
    assert trie.root.is_word is False

def test_insert_and_search_word():
    """Test inserting a word and successfully searching for it."""
    trie = Trie()
    word_to_insert = "apple"
    trie.insert(word_to_insert)

    # Test searching for the inserted word
    assert trie.search(word_to_insert) is True

    # Test searching for a word that is a prefix but not inserted as a full word
    assert trie.search("app") is False

    # Test searching for a word that is longer but shares a prefix
    assert trie.search("applepie") is False

def test_insert_and_search_non_existent_word():
    """Test searching for a word that has not been inserted."""
    trie = Trie()
    trie.insert("hello")

    # Test searching for a completely different word
    assert trie.search("world") is False

    # Test searching for a word that is a prefix of an inserted word but not the word itself
    assert trie.search("hell") is False

def test_insert_multiple_words():
    """Test inserting multiple words and verifying correct word status."""
    trie = Trie()
    trie.insert("cat")
    trie.insert("car")
    trie.insert("caterpillar")

    # Test existing words
    assert trie.search("cat") is True
    assert trie.search("car") is True
    assert trie.search("caterpillar") is True

    # Test non-existent words
    assert trie.search("ca") is False
    assert trie.search("dog") is False

def test_starts_with_prefix_exists():
    """Test startsWith when the prefix exists in the trie."""
    trie = Trie()
    trie.insert("apple")
    trie.insert("apply")

    # Test prefix that is a full word
    assert trie.starts_with("apple") is True

    # Test prefix that is a prefix of an inserted word
    assert trie.starts_with("app") is True
    assert trie.starts_with("appl") is True

    # Test prefix that is longer than any word
    assert trie.starts_with("applepie") is False

def test_starts_with_prefix_does_not_exist():
    """Test startsWith when the prefix does not exist in the trie."""
    trie = Trie()
    trie.insert("hello")

    # Test prefix that is completely different
    assert trie.starts_with("world") is False

    # Test prefix that is a partial match but not a valid path
    assert trie.starts_with("hellp") is False

    # Test empty prefix (should always return True as root exists)
    assert trie.starts_with("") is True

def test_trie_edge_case_empty_string_insert():
    """Test inserting an empty string (should mark root as a word)."""
    trie = Trie()
    trie.insert("")
    
    # Based on implementation: insert("") will set root.is_word = True
    assert trie.search("") is True
    assert trie.starts_with("") is True
    
    # Inserting a non-empty word afterwards
    trie.insert("a")
    assert trie.search("") is True
    assert trie.search("a") is True
    assert trie.search("b") is False