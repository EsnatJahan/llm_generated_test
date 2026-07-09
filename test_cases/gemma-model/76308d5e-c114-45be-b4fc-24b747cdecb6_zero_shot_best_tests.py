import sys
from __future__ import annotations
import pytest
from source_module import Letter, TreeNode, parse_file, build_tree, traverse_tree, huffman

@pytest.fixture
def sample_file(tmp_path):
    """Fixture to create a temporary file with specific content."""
    file_path = tmp_path / "test_file.txt"
    content = "aabacaba"
    file_path.write_text(content)
    return str(file_path)

def test_letter_initialization_and_repr():
    """Test the __init__ and __repr__ methods of the Letter class."""
    letter = Letter("a", 10)
    assert letter.letter == "a"
    assert letter.freq == 10
    assert letter.bitstring == {}
    assert repr(letter) == "a:10"

def test_tree_node_initialization():
    """Test the __init__ method of the TreeNode class."""
    # Test case where children are Letters
    left_letter = Letter("b", 5)
    right_letter = Letter("c", 8)
    node = TreeNode(13, left_letter, right_letter)
    assert node.freq == 13
    assert node.left is left_letter
    assert node.right is right_letter

    # Test case where children are other TreeNodes (simplified structure for testing)
    left_node = TreeNode(5, Letter("d", 1), Letter("e", 1))
    right_node = Letter("f", 10)
    node2 = TreeNode(15, left_node, right_node)
    assert node2.freq == 15
    assert node2.left is left_node
    assert node2.right is right_node

def test_parse_file_basic_case(sample_file):
    """Test parse_file with a simple string, checking frequency counting and sorting."""
    # Content: "aabacaba"
    # Frequencies: a: 5, b: 2, c: 2
    # Expected sorted list (by freq, then implicitly by insertion order if freqs are equal, but sort is stable):
    # Letter('b', 2), Letter('c', 2), Letter('a', 5) or Letter('c', 2), Letter('b', 2), Letter('a', 5)
    # Since the sort key is only freq, the order of letters with the same frequency depends on Python's sort stability.
    # We check the resulting list structure and frequencies.
    
    letters = parse_file(sample_file)
    
    assert len(letters) == 3
    
    # Check frequencies
    freqs = sorted([l.freq for l in letters])
    assert freqs == [2, 2, 5]
    
    # Check letter presence
    letters_map = {l.letter: l.freq for l in letters}
    assert letters_map['a'] == 5
    assert letters_map['b'] == 2
    assert letters_map['c'] == 2

def test_parse_file_empty_file():
    """Test parse_file with an empty file."""
    file_path = "/tmp/empty_file.txt"
    with open(file_path, 'w') as f:
        pass
    
    letters = parse_file(file_path)
    assert len(letters) == 0

def test_parse_file_single_character():
    """Test parse_file with a file containing only one character."""
    file_path = "/tmp/single_char.txt"
    file_path.write_text("z")
    
    letters = parse_file(file_path)
    assert len(letters) == 1
    assert letters[0].letter == "z"
    assert letters[0].freq == 1

def test_build_tree_simple_case():
    """Test build_tree with a small, known set of letters."""
    # Input letters sorted by frequency (as parse_file returns them sorted)
    l1 = Letter("a", 1)
    l2 = Letter("b", 2)
    l3 = Letter("c", 3)
    l4 = Letter("d", 4)
    
    letters = [l1, l2, l3, l4]
    
    # Step 1: Combine l1(1) and l2(2) -> Node