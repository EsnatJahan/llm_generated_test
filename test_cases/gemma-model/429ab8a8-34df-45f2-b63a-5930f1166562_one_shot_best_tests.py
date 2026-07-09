import collections
import pytest
from source_module import Trie, TrieNode

def test_trie_initialization():
    """Test that a Trie can be initialized correctly with a root node."""
    trie = Trie()
    # We can check if the root exists implicitly by testing methods,
    # but we can check the structure if needed. For now, just ensure it initializes.
    assert isinstance(trie, Trie)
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

def test_insert_and_search_non_existent_word():
    """Test searching for a word that has not been inserted."""
    trie = Trie()
    trie.insert("hello")
    
    # Test searching for a completely different word
    assert trie.search("world") is False
    
    # Test searching for a word that is a prefix but not marked as a word
    assert trie.search("hell") is False

def test_insert_multiple_words():
    """Test inserting multiple words and verifying correct search results."""
    trie = Trie()
    trie.insert("cat")
    trie.insert("car")
    trie.insert("caterpillar")
    
    # Test existing words
    assert trie.search("cat") is True
    assert trie.search("car") is True
    assert trie.search("caterpillar") is True
    
    # Test non-existent word
    assert trie.search("ca") is False
    assert trie.search("dog") is False

def test_starts_with_exact_prefix():
    """Test startsWith when the prefix exactly matches an inserted word."""
    trie = Trie()
    word = "testing"
    trie.insert(word)
    
    assert trie.starts_with(word) is True

def test_starts_with_prefix_of_inserted_word():
    """Test startsWith when the prefix is a prefix of an inserted word."""
    trie = Trie()
    word = "algorithm"
    trie.insert(word)
    
    assert trie.starts_with("algo") is True
    assert trie.starts_with("algoritm") is True

def test_starts_with_non_existent_prefix():
    """Test startsWith when the prefix does not exist in the trie."""
    trie = Trie()
    trie.insert("apple")
    
    assert trie.starts_with("banana") is False
    assert trie.starts_with("b") is False

def test_starts_with_empty_string():
    """Test startsWith with an empty prefix, which should always return True."""
    trie = Trie()
    trie.insert("test")
    
    assert trie.starts_with("") is True

def test_trie_case_sensitivity():
    """Test that the Trie is case-sensitive (assuming input constraint a-z)."""
    trie = Trie()
    trie.insert("Apple")
    
    # Should fail because the implementation assumes lowercase a-z
    assert trie.search("apple") is False
    assert trie.starts_with("Apple") is True
    assert trie.starts_with("apple") is False

# --- New tests from Iteration 2 ---
import collections
import pytest
from unittest.mock import patch
from source_module import Trie, TrieNode

def test_trie_initialization():
    """Test that a new Trie instance is initialized correctly with a root node."""
    trie = Trie()
    # We can check if the root exists, although checking internal structure is usually discouraged,
    # for initialization, we ensure the root is present.
    assert trie.root is not None
    assert trie.root.children == {}
    assert trie.root.is_word is False

def test_insert_and_search_word():
    """Test inserting a word and successfully searching for it."""
    trie = Trie()
    word = "cat"
    trie.insert(word)
    assert trie.search(word) is True

def test_insert_and_search_non_existent_word():
    """Test inserting a word and searching for a word that was never inserted."""
    trie = Trie()
    trie.insert("dog")
    assert trie.search("cat") is False

def test_insert_multiple_words():
    """Test inserting multiple words, ensuring existing words can still be found."""
    trie = Trie()
    trie.insert("apple")
    trie.insert("app")
    trie.insert("apply")

    assert trie.search("apple") is True
    assert trie.search("app") is True
    assert trie.search("apply") is True
    assert trie.search("appl") is False # Should not be marked as a word

def test_starts_with_exact_prefix():
    """Test starts_with when the prefix exactly matches an inserted word."""
    trie = Trie()
    word = "hello"
    trie.insert(word)
    assert trie.starts_with("hello") is True

def test_starts_with_prefix_of_inserted_word():
    """
    FIX: This test previously failed. It checks if a prefix that is a valid
    start of an inserted word returns True.
    """
    trie = Trie()
    word = "testing"
    trie.insert(word)
    assert trie.starts_with("test") is True
    assert trie.starts_with("tes") is True

def test_starts_with_non_existent_prefix():
    """Test starts_with when the prefix does not exist in the trie."""
    trie = Trie()
    trie.insert("apple")
    assert trie.starts_with("banana") is False
    assert trie.starts_with("bana") is False

def test_starts_with_empty_string():
    """
    FIX: This test was incomplete/missing. An empty prefix should always return True
    as the root node exists.
    """
    trie = Trie()
    assert trie.starts_with("") is True

def test_search_edge_case_empty_word():
    """Test searching for an empty string. Should return False unless an empty string was explicitly inserted (which is not supported by the current insert logic)."""
    trie = Trie()
    # Inserting an empty string is not explicitly supported by the loop structure,
    # so search should fail immediately or return False.
    assert trie.search("") is False

def test_search_case_sensitivity():
    """Test that the search is case-sensitive, as per the assumption that inputs are lowercase a-z."""
    trie = Trie()
    trie.insert("word")
    assert trie.search("Word") is False
    assert trie.search("word") is True

def test_trie_deep_structure_and_branching():
    """
    Test a complex structure with branching to ensure deep traversal works correctly
    for both search and startsWith.
    """
    trie = Trie()
    trie.insert("apple")
    trie.insert("apply")
    trie.insert("app")

    # Test search deep path
    assert trie.search("apply") is True

    # Test startsWith deep path
    assert trie.starts_with("app") is True
    assert trie.starts_with("appl") is True
    assert trie.starts_with("applepie") is False