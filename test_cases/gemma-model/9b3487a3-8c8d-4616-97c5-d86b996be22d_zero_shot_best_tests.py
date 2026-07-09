import os
import pytest
from source_module import split

def test_split_with_url_path():
    """
    Tests the split function with a URL-like path structure.
    Example: https://algorithms/unix/test.py
    """
    path = "https://algorithms/unix/test.py"
    # rpartition('/') on "https://algorithms/unix/test.py" yields:
    # ('https://algorithms/unix', '/', 'test.py')
    expected = ["https://algorithms/unix", "test.py"]
    assert split(path) == expected

def test_split_with_file_path():
    """
    Tests the split function with a standard file path structure.
    Example: algorithms/unix/test.py
    """
    path = "algorithms/unix/test.py"
    # rpartition('/') on "algorithms/unix/test.py" yields:
    # ('algorithms/unix', '/', 'test.py')
    expected = ["algorithms/unix", "test.py"]
    assert split(path) == expected

def test_split_with_no_slash():
    """
    Tests the split function when the path contains no slashes.
    rpartition('/') returns ('', '', path)
    """
    path = "filename.txt"
    # rpartition('/') on "filename.txt" yields: ('', '', 'filename.txt')
    expected = ["", "filename.txt"]
    assert split(path) == expected

def test_split_with_leading_slash():
    """
    Tests the split function when the path starts with a slash (absolute path style).
    Example: /path/to/file.txt
    """
    path = "/path/to/file.txt"
    # rpartition('/') on "/path/to/file.txt" yields:
    # ('/path/to', '/', 'file.txt')
    expected = ["/path/to", "file.txt"]
    assert split(path) == expected

def test_split_with_multiple_slashes_at_end():
    """
    Tests the split function when the path ends with a slash.
    Example: algorithms/unix/
    """
    path = "algorithms/unix/"
    # rpartition('/') on "algorithms/unix/" yields:
    # ('algorithms/unix', '/', '')
    expected = ["algorithms/unix", ""]
    assert split(path) == expected

def test_split_with_only_slash():
    """
    Tests the split function when the input is just a slash.
    """
    path = "/"
    # rpartition('/') on "/" yields: ('', '/', '')
    expected = ["", ""]
    assert split(path) == expected

def test_split_with_multiple_slashes_in_middle():
    """
    Tests the split function with multiple slashes in the path.
    Example: a//b/c.txt
    """
    path = "a//b/c.txt"
    # rpartition('/') on "a//b/c.txt" yields:
    # ('a//b', '/', 'c.txt')
    expected = ["a//b", "c.txt"]
    assert split(path) == expected

def test_split_with_trailing_slash_on_url_like_path():
    """
    Tests the split function with a URL-like path ending in a slash.
    Example: https://algorithms/unix/
    """
    path = "https://algorithms/unix/"
    # rpartition('/') on "https://algorithms/unix/" yields:
    # ('https://algorithms/unix', '/', '')
    expected = ["https://algorithms/unix", ""]
    assert split(path) == expected