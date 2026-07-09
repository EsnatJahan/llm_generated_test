import sys
from __future__ import annotations
import pytest
from source_module import Letter, TreeNode, parse_file, build_tree, traverse_tree, huffman

@pytest.fixture
def sample_file(tmp_path):
    """Fixture to create a temporary file with specific content."""
    file_path = tmp_path / "test_input.txt"
    content = "aabcc"
    file_path.write_text(content)
    return str(file_path)

def test_letter_init(sample_file):
    """Test the __init__ method of the Letter class."""
    letter = Letter("a", 10)
    assert letter.letter == "a"
    assert letter.freq == 10
    assert letter.bitstring == {}

def test_letter_repr(sample_file):
    """Test the __repr__ method of the Letter class."""
    letter = Letter("b", 5)
    assert repr(letter) == "b:5"

def test_parse_file_basic(sample_file):
    """Test parse_file with a simple string input."""
    # Input: "aabcc" -> a:2, b:1, c:2
    # Expected sorted by frequency: b:1, a:2, c:2 (order of a/c might depend on stable sort or implementation detail, but frequency order is key)
    # The implementation sorts by freq, then implicitly by letter if freqs are equal (due to sorted((Letter(...), key=lambda x: x.freq)))
    
    letters = parse_file(sample_file)
    
    # Check counts
    assert len(letters) == 3
    
    # Check frequencies (b=1, a=2, c=2)
    # The sorting key is only freq.
    
    # Check if the resulting list contains the correct letters with correct frequencies
    freq_map = {l.letter: l.freq for l in letters}
    assert freq_map['b'] == 1
    assert freq_map['a'] == 2
    assert freq_map['c'] == 2

    # Check sorting order (b must be first)
    assert letters[0].letter == 'b'
    
def test_parse_file_empty_file(tmp_path):
    """Test parse_file with an empty file."""
    file_path = tmp_path / "empty.txt"
    file_path.write_text("")
    
    letters = parse_file(str(file_path))
    assert letters == []

def test_parse_file_single_char(tmp_path):
    """Test parse_file with a single character file."""
    file_path = tmp_path / "a.txt"
    file_path.write_text("a")
    
    letters = parse_file(str(file_path))
    assert len(letters) == 1
    assert letters[0].letter == 'a'
    assert letters[0].freq == 1

def test_build_tree_simple(sample_file):
    """Test build_tree with a small, known set of letters."""
    # Create a list of Letters manually for deterministic testing
    l_a = Letter('a', 5)
    l_b = Letter('b', 9)
    l_c = Letter('c', 12)
    l_d = Letter('d', 13)
    
    letters = [l_a, l_b, l_c, l_d]
    
    # Expected steps:
    # 1. Pop a(5), b(9). New node N1(14). List: [c(12), d(13), N1(14)] (sorted)
    # 2. Pop c(12), d(13). New node N2(25). List: [N1(14), N2(25)] (sorted)
    # 3. Pop N1(14), N2(25). New root N3(39).
    
    root = build_tree(letters)
    
    assert isinstance(root, TreeNode)
    assert root.freq == 39
    
    # Check structure (This is complex to assert fully without knowing exact tie-breaking in pop(0) and sort stability, 
    # but we check the final root frequency)