import pytest
from source_module import split
import os

def test_split_url_path():
    """Test splitting a URL-like path."""
    url_path = "https://algorithms/unix/test.py"
    expected = ["https://algorithms/unix", "test.py"]
    assert split(url_path) == expected

def test_split_file_path():
    """Test splitting a standard file path."""
    file_path = "algorithms/unix/test.py"
    expected = ["algorithms/unix", "test.py"]
    assert split(file_path) == expected

def test_split_path_with_no_slash():
    """Test splitting a path that contains no slashes."""
    path = "filename.txt"
    # rpartition('/') returns ('', '', 'filename.txt')
    expected = ["", "filename.txt"]
    assert split(path) == expected

def test_split_path_ending_with_slash():
    """Test splitting a path that ends with a slash."""
    path = "algorithms/unix/"
    # rpartition('/') returns ('algorithms/unix', '/', '')
    # parts[0] = 'algorithms/unix'
    # parts[2] = ''
    expected = ["algorithms/unix", ""]
    assert split(path) == expected

def test_split_path_root_only():
    """Test splitting a path that is just a root directory."""
    path = "/"
    # rpartition('/') returns ('', '/', '')
    expected = ["", ""]
    assert split(path) == expected

def test_split_path_with_multiple_slashes():
    """Test splitting a path with multiple consecutive slashes."""
    path = "a//b/c.txt"
    # rpartition('/') splits at the last one: ('a//b', '/', 'c.txt')
    expected = ["a//b", "c.txt"]
    assert split(path) == expected

def test_split_path_with_trailing_slash_and_multiple_slashes():
    """Test splitting a path ending with multiple slashes."""
    path = "algorithms/unix//test.py/"
    # rpartition('/') splits at the last one: ('algorithms/unix//test.py', '/', '')
    expected = ["algorithms/unix//test.py", ""]
    assert split(path) == expected