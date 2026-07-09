import pytest
from source_module import LinkedDeque

def test_initialization_state():
    """Test that a newly initialized LinkedDeque is empty and size is 0."""
    d = LinkedDeque()
    assert d.is_empty() is True
    assert len(d) == 0

def test_initial_structure_and_size():
    """Test the internal structure setup and initial size of the deque."""
    d = LinkedDeque()
    # We can't directly test _header/_trailer structure easily without access,
    # but we can test public interface consistency.
    assert d.is_empty() is True
    assert len(d) == 0

def test_has_next_and_prev_on_empty():
    """Test has_next_and_prev on an empty deque (should not be directly testable via public API, testing internal structure access if possible)."""
    # Since has_next_and_prev is on _Node, we test it indirectly via operations that create nodes.
    # For the base class method, we rely on the fact that the header/trailer nodes are initialized correctly.
    d = LinkedDeque()
    # Accessing internal structure to test the base class method directly
    node = d._header._next
    assert node.has_next_and_prev() == " Prev -> None, Next -> True" # _next points to _trailer

def test_add_first_and_first_retrieval_sequence():
    """Test adding elements to the front and retrieving the first element."""
    d = LinkedDeque()
    
    # Test case 1: Add 'A'
    d.add_first('A')
    assert d.first() == 'A'
    assert len(d) == 1

    # Test case 2: Add 'B' (Should be before 'A')
    d.add_first('B')
    assert d.first() == 'B'
    assert len(d) == 2

    # Test case 3: Test complex string insertion (from doctest)
    d_str = LinkedDeque()
    d_str.add_first('AV')
    assert d_str.first() == 'AV'
    assert len(d_str) == 1

def test_add_last_and_last_retrieval_sequence():
    """Test adding elements to the end and retrieving the last element."""
    d = LinkedDeque()
    
    # Test case 1: Add 'A'
    d.add_last('A')
    assert d.last() == 'A'
    assert len(d) == 1

    # Test case 2: Add 'B' (Should be after 'A')
    d.add_last('B')
    assert d.last() == 'B'
    assert len(d) == 2

    # Test case 3: Test complex string insertion (from doctest)
    d_str = LinkedDeque()
    d_str.add_last('B')
    assert d_str.last() == 'B'
    assert len(d_str) == 1

def test_mixed_operations_and_size():
    """Test a sequence of add/remove operations to verify correct state and size."""
    d = LinkedDeque()
    
    # 1. Add first 'A'
    d.add_first('A')
    assert len(d) == 1
    assert d.first() == 'A'

    # 2. Add last 'B'
    d.add_last('B')
    assert len(d) == 2
    assert d.last() == 'B'

    # 3. Add first 'C'
    d.add_first('C')
    assert len(d) == 3
    assert d.first() == 'C'
    assert d.last() == 'B'

    # 4. Remove first (should remove 'C')
    removed_first = d.remove_first()
    assert removed_first == 'C'
    assert len(d) == 2
    assert d.first() == 'A'
    assert d.last() == 'B'

    # 5. Remove last (should remove 'B')
    removed_last = d.remove_last()
    assert removed_last == 'B'
    assert len(d) == 1
    assert d.first() == 'A'
    assert d.last() == 'A'

    #

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import LinkedDeque

def test_first_retrieval_sequence_from_docs():
    """
    Test the sequence of operations described in the first doctest for first() method.
    This covers the path where add_first is called before first() is called.
    """
    d = LinkedDeque()
    # d.add_first('A').first() -> 'A'
    result1 = d.add_first('A').first()
    assert result1 == 'A'

    # d.add_first('B').first() -> 'B' (This tests subsequent insertion)
    result2 = d.add_first('B').first()
    assert result2 == 'B'

def test_last_retrieval_sequence_from_docs():
    """
    Test the sequence of operations described in the last doctest for last() method.
    This covers the path where add_last is called before last() is called.
    """
    d = LinkedDeque()
    # d.add_last('A').last() -> 'A'
    result1 = d.add_last('A').last()
    assert result1 == 'A'

    # d.add_last('B').last() -> 'B' (This tests subsequent insertion)
    result2 = d.add_last('B').last()
    assert result2 == 'B'

def test_add_first_and_first_retrieval_combined():
    """
    Test the specific doctest case: LinkedDeque().add_first('AV').first() == 'AV'.
    This verifies the _insert logic when the element is a string.
    """
    d = LinkedDeque()
    result = d.add_first('AV').first()
    assert result == 'AV'

def test_add_last_and_last_retrieval_combined():
    """
    Test the specific doctest case: LinkedDeque().add_last('B').last() == 'B'.
    This verifies the _insert logic when the element is a string.
    """
    d = LinkedDeque()
    result = d.add_last('B').last()
    assert result == 'B'

def test_is_empty_initial_state():
    """
    Test the initial state of the LinkedDeque, verifying is_empty() returns True.
    This covers the initial state check for is_empty().
    """
    d = LinkedDeque()
    assert d.is_empty() is True

def test_remove_first_on_empty_list_raises_index_error():
    """
    Test the boundary condition where remove_first is called on an empty list,
    verifying it raises IndexError as per doctest.
    """
    d = LinkedDeque()
    with pytest.raises(IndexError) as excinfo:
        d.remove_first()
    assert "remove_first from empty list" in str(excinfo.value)

def test_remove_last_on_empty_list_raises_index_error():
    """
    Test the boundary condition where remove_last is called on an empty list,
    verifying it raises IndexError as per doctest.
    """
    d = LinkedDeque()
    with pytest.raises(IndexError) as excinfo:
        d.remove_last()
    assert "remove_first from empty list" in str(excinfo.value)

def test_remove_first_and_is_empty_sequence():
    """
    Test the sequence described in the remove_first doctest: empty -> add_first('A') -> remove_first() -> is_empty()
    This covers the path where removal occurs after insertion.
    """
    d = LinkedDeque()
    # d.is_empty() -> True (Initial state)
    assert d.is_empty() is True

    # d.add_first('A')
    d.add_first('A')

    # d.remove_first() -> 'A'
    result_remove = d.remove_first()
    assert result_remove == 'A'

    # d.is_empty() -> True
    assert d.is_empty() is True