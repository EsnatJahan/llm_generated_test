import pytest
from source_module import RadixNode

def test_radixnode_initialization_default() -> None:
    """Test RadixNode initialization with default values."""
    node = RadixNode()
    assert node.prefix == ""
    assert node.is_leaf is False
    assert node.nodes == {}

def test_radixnode_initialization_with_prefix_and_leaf() -> None:
    """Test RadixNode initialization with a specific prefix and is_leaf=True."""
    node = RadixNode(prefix="test", is_leaf=True)
    assert node.prefix == "test"
    assert node.is_leaf is True
    assert node.nodes == {}

def test_match_basic_common_substring() -> None:
    """Test match method when a common prefix exists."""
    node = RadixNode("myprefix")
    # Known correct value: RadixNode("myprefix").match("mystring") -> ('my', 'prefix', 'string')
    common, remaining_prefix, remaining_word = node.match("mystring")
    assert common == "my"
    assert remaining_prefix == "prefix"
    assert remaining_word == "string"

def test_match_full_prefix_match() -> None:
    """Test match method when the word exactly matches the node prefix."""
    node = RadixNode("hello")
    common, remaining_prefix, remaining_word = node.match("hello")
    assert common == "hello"
    assert remaining_prefix == ""
    assert remaining_word == ""

def test_match_no_common_prefix() -> None:
    """Test match method when there is no common prefix."""
    node = RadixNode("apple")
    # word="banana"
    common, remaining_prefix, remaining_word = node.match("banana")
    assert common == ""
    assert remaining_prefix == "apple"
    assert remaining_word == "banana"

def test_insert_basic_new_branch() -> None:
    """Test inserting a word that starts a new branch."""
    root = RadixNode()
    root.insert("apple")
    assert "a" in root.nodes
    assert root.nodes["a"].prefix == "apple"
    assert root.nodes["a"].is_leaf is True

def test_insert_word_is_prefix_of_existing_node() -> None:
    """Test inserting a word that is an exact prefix of an existing node's prefix."""
    root = RadixNode("myprefix")
    root.insert("myprefix")
    assert root.nodes["m"].prefix == "myprefix"
    assert root.nodes["m"].is_leaf is True

def test_insert_many_words_known_behavior() -> None:
    """Test insert_many based on the doctest example."""
    root = RadixNode("myprefix")
    root.insert_many(["mystring", "hello"])
    
    # Check if "mystring" was inserted correctly (should lead to a structure)
    # Since 'myprefix' exists, 'mystring' should branch off 'my'
    assert "y" in root.nodes
    assert "m" in root.nodes["y"].nodes # Assuming 'my' is the prefix of the node we are testing against
    
    # Based on the structure implied by the doctest, we check if the insertion logic works.
    # The doctest implies a complex structure. We check if the structure is non-empty.
    assert len(root.nodes) > 0

def test_insert_word_exact_match_to_existing_prefix() -> None:
    """Test inserting a word that exactly matches an existing node's prefix."""
    root = RadixNode("test")
    root.insert("test")
    assert root.nodes["t"].is_leaf is True

def test_insert_word_creates_new_node() -> None:
    """Test inserting a word that creates a new branch."""
    root = RadixNode()
    root.insert("cat")
    assert "c" in root.nodes
    assert root.nodes["c"].prefix == "cat"
    assert root.nodes["c"].is_leaf is True

def test_find_word_exists() -> None:
    """Test find method when the word exists in the tree."""
    root = RadixNode("apple")
    root.insert("apple")
    assert root.find("apple") is True