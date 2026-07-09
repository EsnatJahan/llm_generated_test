from __future__ import annotations
from collections.abc import Iterator
from typing import Any
import pytest
from source_module import Node, LinkedQueue

def test_linked_queue_initialization():
    """Test that a new LinkedQueue is initialized correctly with front and rear as None."""
    queue = LinkedQueue()
    assert queue.front is None
    assert queue.rear is None
    assert queue.is_empty() is True

def test_linked_queue_is_empty_initial():
    """Test that an empty queue reports itself as empty."""
    queue = LinkedQueue()
    assert queue.is_empty() is True

def test_linked_queue_put_single_item():
    """Test putting a single item into an empty queue."""
    queue = LinkedQueue()
    item = 10
    queue.put(item)
    assert not queue.is_empty()
    assert queue.get() == item
    assert queue.is_empty() is True

def test_linked_queue_put_multiple_items():
    """Test putting multiple items and verifying order via get()."""
    queue = LinkedQueue()
    items = [5, 9, 'python']
    for item in items:
        queue.put(item)

    assert not queue.is_empty()
    assert queue.get() == 5
    assert queue.get() == 9
    assert queue.get() == 'python'
    assert queue.is_empty() is True

def test_linked_queue_get_from_empty_raises_error():
    """Test that calling get() on an empty queue raises an IndexError."""
    queue = LinkedQueue()
    with pytest.raises(IndexError, match="dequeue from empty queue"):
        queue.get()

def test_linked_queue_get_multiple_items_and_length():
    """Test getting multiple items and checking the final length."""
    queue = LinkedQueue()
    items = list(range(1, 6))  # [1, 2, 3, 4, 5]
    for item in items:
        queue.put(item)

    assert len(queue) == 5
    for i in range(1, 6):
        assert queue.get() == i

    assert queue.is_empty() is True

def test_linked_queue_put_and_get_mixed_types():
    """Test queue functionality with mixed data types."""
    queue = LinkedQueue()
    queue.put(100)
    queue.put("test_str")
    queue.put(3.14)
    queue.put(True)

    assert len(queue) == 4
    assert queue.get() == 100
    assert queue.get() == "test_str"
    assert queue.get() == 3.14
    assert queue.get() == True
    assert queue.is_empty() is True

def test_linked_queue_str_representation_empty():
    """Test the __str__ method for an empty queue."""
    queue = LinkedQueue()
    assert str(queue) == ""

def test_linked_queue_str_representation_populated():
    """Test the __str__ method for a populated queue based on doctest example."""
    queue = LinkedQueue()
    # Setup based on doctest: 1, 2, 3, "Python", 3.14, True
    queue.put(1)
    queue.put(2)
    queue.put(3)
    queue.put("Python")
    queue.put(3.14)
    queue.put(True)

    expected_str = '1 <- 2 <- 3 <- Python <- 3.14 <- True'
    assert str(queue) == expected_str

def test_linked_queue_len_behavior():
    """Test the __len__ method behavior as described in doctests."""
    queue = LinkedQueue()
    
    # Test case 1: Filling and draining
    for i in range(1, 6):
        queue.put(i)
    
    assert len(queue) == 5
    for i in range(1, 6):
        assert len(queue) == 6 - i
        _ = queue.get()
    assert len(queue) == 0

    # Test case 2: Empty queue length
    assert len(queue) == 0

def test_linked_queue_clear():
    """Test the clear method resets the queue state."""
    queue = LinkedQueue()
    queue