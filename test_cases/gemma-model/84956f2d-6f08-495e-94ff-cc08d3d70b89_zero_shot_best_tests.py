import pytest
from source_module import RadixNode

def test_radixnode_initialization() -> None:
    """Test the initialization of RadixNode with default and custom arguments."""
    node = RadixNode()
    assert node.prefix == ""
    assert node.is_leaf is False
    assert node.nodes == {}

    node_leaf = RadixNode(prefix="test", is_leaf=True)
    assert node_leaf.prefix == "test"
    assert node_leaf.is_leaf is True
    assert node_leaf.nodes == {}

def test_match_basic_common_substring() -> None:
    """Test the match method when a common prefix exists."""
    node = RadixNode("myprefix")
    # Expected: ('my', 'prefix', 'string') based on doctest
    result = node.match("mystring")
    assert result == ('my', 'prefix', 'string')

def test_match_full_prefix_match() -> None:
    """Test the match method when the word starts with the prefix."""
    node = RadixNode("prefix")
    # Expected: ('prefix', '', '')
    result = node.match("prefix")
    assert result == ('prefix', '', '')

def test_match_no_common_substring() -> None:
    """Test the match method when there is no common starting character."""
    node = RadixNode("apple")
    # 'banana' starts with 'b', not 'a'
    result = node.match("banana")
    # Since the loop breaks immediately, x=0.
    # self.prefix[:0] = ""
    # self.prefix[0:] = "apple"
    # word[0:] = "banana"
    assert result == ("", "apple", "banana")

def test_insert_single_word() -> None:
    """Test inserting a single word into a new node."""
    root = RadixNode()
    root.insert("word")
    # Check if the structure is correct (should be a leaf node under root)
    assert "w" in root.nodes
    assert root.nodes["w"].prefix == "word"
    assert root.nodes["w"].is_leaf is True

def test_insert_word_as_prefix() -> None:
    """Test inserting a word that matches the current node's prefix."""
    root = RadixNode("prefix")
    root.insert("prefix")
    # Case 1: If the word is the prefix of the node, we set the current node as leaf
    assert root.is_leaf is True
    assert root.prefix == "prefix"

def test_insert_word_creates_new_branch() -> None:
    """Test inserting a word that starts a new branch."""
    root = RadixNode()
    root.insert("apple")
    # Check if a node for 'a' exists
    assert "a" in root.nodes
    assert root.nodes["a"].prefix == "apple"
    assert root.nodes["a"].is_leaf is True

def test_insert_word_follows_existing_branch() -> None:
    """Test inserting a word that continues an existing branch."""
    root = RadixNode("myprefix")
    root.insert("mystring")
    # Check if the structure correctly handles the match and insertion
    # Based on the logic, 'mystring' should be inserted under 'y' branch if 'y' existed,
    # but here it should create a new node structure based on the logic flow.
    # Since 'myprefix' is the prefix, and 'mystring' starts with 'm', this tests Case 2/3/4 logic.
    # Let's trace: word="mystring", self.prefix="myprefix"
    # word[0] = 'm'. 'm' is not in self.nodes (which is empty). -> Case 2
    assert "m" in root.nodes
    assert root.nodes["m"].prefix == "mystring"
    assert root.nodes["m"].is_leaf is True

def test_insert_many_words_complex() -> None:
    """Test insert_many with words that share prefixes and diverge."""
    root = RadixNode()
    words = ["myprefix", "myprefixA", "myprefixAA"]
    root.insert_many(words)

    # Based on doctest: root.print_tree() structure check
    # The structure implies:
    # Root -> 'm' -> 'y