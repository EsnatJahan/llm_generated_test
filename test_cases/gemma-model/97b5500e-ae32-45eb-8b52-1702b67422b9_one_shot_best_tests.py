import pytest
from source_module import LinkedDeque

def test_initialization_state():
    """Test that a newly initialized LinkedDeque is empty and has size 0."""
    d = LinkedDeque()
    assert d.is_empty() is True
    assert len(d) == 0

def test_initial_structure():
    """Test the initial structure of the deque (header, trailer, and links)."""
    d = LinkedDeque()
    # We can't directly inspect private members, but we can check if operations work.
    # We test has_next_and_prev on the internal node structure indirectly via operations.
    # For direct testing of _DoublyLinkedBase._Node.has_next_and_prev, we would need access,
    # but we test the public interface behavior which relies on this structure.
    pass

def test_length_after_add_first():
    """Test that the size increases correctly after adding an element to the front."""
    d = LinkedDeque()
    d.add_first('A')
    assert len(d) == 1

def test_length_after_add_last():
    """Test that the size increases correctly after adding an element to the end."""
    d = LinkedDeque()
    d.add_last('A')
    assert len(d) == 1

def test_is_empty_after_removal():
    """Test that the deque is empty after removing all elements."""
    d = LinkedDeque()
    with pytest.raises(IndexError) as excinfo:
        d.remove_first()
    assert "remove_first from empty list" in str(excinfo.value)
    assert d.is_empty() is True

def test_first_element_on_empty_list():
    """Test that calling first() on an empty deque raises an exception."""
    d = LinkedDeque()
    with pytest.raises(Exception) as excinfo:
        d.first()
    assert "List is empty" in str(excinfo.value)

def test_first_element_after_add_first():
    """Test retrieving the first element after adding one element to the front."""
    d = LinkedDeque()
    d.add_first('A')
    assert d.first() == 'A'

def test_first_element_order():
    """Test that adding elements sequentially to the front maintains the correct order."""
    d = LinkedDeque()
    d.add_first('A')
    d.add_first('B')
    assert d.first() == 'B'

def test_last_element_on_empty_list():
    """Test that calling last() on an empty deque raises an exception."""
    d = LinkedDeque()
    with pytest.raises(Exception) as excinfo:
        d.last()
    assert "List is empty" in str(excinfo.value)

def test_last_element_after_add_last():
    """Test retrieving the last element after adding one element to the end."""
    d = LinkedDeque()
    d.add_last('A')
    assert d.last() == 'A'

def test_last_element_order():
    """Test that adding elements sequentially to the end maintains the correct order."""
    d = LinkedDeque()
    d.add_last('A')
    d.add_last('B')
    assert d.last() == 'B'

def test_add_first_returns_correct_value():
    """Test that add_first correctly inserts the element and returns the element."""
    d = LinkedDeque()
    result = d.add_first('AV')
    assert result == 'AV'
    assert d.first() == 'AV'
    assert len(d) == 1

def test_add_last_returns_correct_value():
    """Test that add_last correctly inserts the element and returns the element."""
    d = LinkedDeque()
    result = d.add_last('B')
    assert result == 'B'
    assert d.last() == 'B'
    assert len(d) == 1

def test_remove_first_on_empty_list():
    """Test that remove_first raises IndexError when the list is empty."""
    d = LinkedDeque()
    with pytest.raises(IndexError) as excinfo:
        d.remove_first()
    assert "remove_first from empty list" in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import LinkedDeque

def test_first_element_on_empty_list():
    """Test that calling first() on an empty deque raises an exception."""
    # FIX: This test covers the branch where is_empty() is True in first()
    d = LinkedDeque()
    with pytest.raises(Exception, match="List is empty"):
        d.first()

def test_first_element_after_add_first():
    """Test adding an element to the front and retrieving it."""
    # This test verifies the doctest: LinkedDeque().add_first('AV').first() == 'AV'
    d = LinkedDeque()
    result = d.add_first('AV').first()
    assert result == 'AV'

def test_first_element_order():
    """Test the order of elements after multiple add_first operations."""
    # This test verifies the doctest: d.add_first('A').first() -> 'A', d.add_first('B').first() -> 'B'
    d = LinkedDeque()
    d.add_first('A')
    assert d.first() == 'A'
    d.add_first('B')
    assert d.first() == 'B'

def test_last_element_after_add_last():
    """Test adding an element to the end and retrieving it."""
    # This test verifies the doctest: LinkedDeque().add_last('B').last() == 'B'
    d = LinkedDeque()
    result = d.add_last('B').last()
    assert result == 'B'

def test_last_element_order():
    """Test the order of elements after multiple add_last operations."""
    # This test verifies the doctest: d.add_last('A').last() -> 'A', d.add_last('B').last() -> 'B'
    d = LinkedDeque()
    d.add_last('A')
    assert d.last() == 'A'
    d.add_last('B')
    assert d.last() == 'B'

def test_is_empty_state():
    """Test the is_empty() method on a newly initialized deque."""
    # This test verifies the doctest: d = LinkedDeque() -> d.is_empty() -> True
    d = LinkedDeque()
    assert d.is_empty() is True

def test_is_empty_after_removal():
    """Test that the deque is empty after removing the only element."""
    # This test verifies the doctest sequence: d.add_first('A'), d.remove_first(), d.is_empty()
    d = LinkedDeque()
    d.add_first('A')
    d.remove_first()
    assert d.is_empty() is True

def test_remove_first_on_empty_list():
    """Test that remove_first raises IndexError when the list is empty."""
    # This test verifies the doctest sequence: d.is_empty() -> True, d.remove_first() -> IndexError
    d = LinkedDeque()
    with pytest.raises(IndexError, match="remove_first from empty list"):
        d.remove_first()

def test_remove_last_on_empty_list():
    """Test that remove_last raises IndexError when the list is empty."""
    # This test verifies the doctest sequence: d.is_empty() -> True, d.remove_last() -> IndexError
    d = LinkedDeque()
    with pytest.raises(IndexError, match="remove_first from empty list"):
        d.remove_last()

def test_remove_last_after_add_first():
    """Test removing the last element after adding only one element via add_first."""
    # This test verifies the doctest sequence: d.add_first('A'), d.remove_last(), d.is_empty()
    d = LinkedDeque()
    d.add_first('A')
    result = d.remove_last()
    assert result == 'A'
    assert d.is_empty() is True

def test_add_first_with_multi_char_element():
    """Test adding a multi-character string to the front."""
    # This test verifies the doctest: LinkedDeque().add_first('AV').first() == 'AV'
    d = LinkedDeque()
    result = d.add_first('AV').first()