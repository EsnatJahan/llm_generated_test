from __future__ import annotations
from collections.abc import Iterator
from typing import Any
import pytest
from source_module import LinkedQueue, Node

def test_linked_queue_initialization():
    """Test that a newly created LinkedQueue is empty."""
    queue = LinkedQueue()
    assert queue.is_empty() is True
    assert len(queue) == 0
    assert queue.front is None
    assert queue.rear is None

def test_node_initialization():
    """Test the initialization of a Node."""
    node = Node(42)
    assert node.data == 42
    assert node.next is None

def test_put_on_empty_queue():
    """Test putting the first item onto an empty queue."""
    queue = LinkedQueue()
    item = 100
    queue.put(item)
    assert not queue.is_empty()
    assert len(queue) == 1
    assert queue.front is not None
    assert queue.rear is not None
    assert queue.front.data == item
    assert queue.rear.data == item
    assert queue.front.next is None
    assert queue.rear.next is None

def test_put_multiple_items():
    """Test putting multiple items sequentially."""
    queue = LinkedQueue()
    queue.put(5)
    queue.put(9)
    queue.put('python')

    assert not queue.is_empty()
    assert len(queue) == 3
    assert queue.front.data == 5
    assert queue.front.next.data == 9
    assert queue.rear.data == 'python'
    assert queue.front.next.next.data == 'python'
    assert queue.rear.next is None

def test_get_from_empty_queue_raises_error():
    """Test that calling get() on an empty queue raises an IndexError."""
    queue = LinkedQueue()
    with pytest.raises(IndexError, match="dequeue from empty queue"):
        queue.get()

def test_get_single_item():
    """Test retrieving the front item from a queue with one element."""
    queue = LinkedQueue()
    item = 42
    queue.put(item)
    retrieved_item = queue.get()
    assert retrieved_item == item
    assert queue.is_empty() is True
    assert len(queue) == 0

def test_get_multiple_items_order_preservation():
    """Test retrieving items in FIFO order."""
    queue = LinkedQueue()
    items_to_put = [1, 2, 3]
    for item in items_to_put:
        queue.put(item)

    assert len(queue) == 3
    assert queue.get() == 1
    assert queue.get() == 2
    assert queue.get() == 3
    assert queue.is_empty() is True
    assert len(queue) == 0

def test_get_multiple_items_mixed_types():
    """Test retrieving items of mixed data types."""
    queue = LinkedQueue()
    queue.put(10)
    queue.put("hello")
    queue.put(3.14)

    assert queue.get() == 10
    assert queue.get() == "hello"
    assert queue.get() == 3.14
    assert queue.is_empty() is True

def test_len_after_multiple_puts():
    """Test __len__ after adding several elements."""
    queue = LinkedQueue()
    for i in range(1, 6):
        queue.put(i)
    assert len(queue) == 5

def test_len_after_multiple_gets():
    """Test __len__ after retrieving elements."""
    queue = LinkedQueue()
    queue.put(1)
    queue.put(2)
    queue.put(3)
    assert len(queue) == 3
    queue.get()
    assert len(queue) == 2
    queue.get()
    assert len(queue) == 1
    queue.get()
    assert len(queue) == 0

def test_iter_behavior():
    """Test the __iter__ method yields elements in FIFO order."""
    queue = LinkedQueue()
    queue.put('A')
    queue.put('B')
    queue.put('C')

    result = list(queue)
    assert result == ['A', 'B', 'C']
    assert queue

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections.abc import Iterator
from typing import Any
import pytest
from unittest.mock import patch
from source_module import LinkedQueue, Node

def test_len_behavior_with_put_and_get():
    """
    FIX: Testing the __len__ method to ensure it correctly reflects the queue size
    after putting and getting elements, covering the logic implied by the doctests.
    """
    queue = LinkedQueue()
    queue.put(10)
    queue.put(20)
    assert len(queue) == 2

    assert queue.get() == 10
    assert len(queue) == 1
    assert queue.get() == 20
    assert len(queue) == 0

def test_len_behavior_with_clear():
    """
    FIX: Testing the __len__ method after clearing the queue to ensure it returns 0.
    This covers the path leading to the final state after clear().
    """
    queue = LinkedQueue()
    queue.put(1)
    queue.put(2)
    assert len(queue) == 2

    queue.clear()
    assert len(queue) == 0

def test_str_representation_with_mixed_types():
    """
    FIX: Testing the __str__ method with mixed data types (int, float, bool)
    to ensure the string joining logic works as expected based on the doctest.
    """
    queue = LinkedQueue()
    queue.put(1)
    queue.put(2)
    queue.put(3)
    queue.put("Python")
    queue.put(3.14)
    queue.put(True)

    expected_str = '1 <- 2 <- 3 <- Python <- 3.14 <- True'
    assert str(queue) == expected_str

def test_is_empty_behavior_after_put():
    """
    FIX: Testing is_empty() after putting items to ensure it returns False when the queue is not empty.
    This covers the branch where len(self) != 0.
    """
    queue = LinkedQueue()
    assert queue.is_empty() == True

    queue.put(5)
    assert queue.is_empty() == False

def test_get_raises_index_error_on_empty_queue():
    """
    FIX: Explicitly testing the IndexError raised by get() when the queue is empty,
    which is crucial for robustness.
    """
    queue = LinkedQueue()
    with pytest.raises(IndexError, match="dequeue from empty queue"):
        queue.get()

def test_put_on_empty_queue_sets_front_and_rear():
    """
    FIX: Testing the specific path in put() where the queue is empty, ensuring both front and rear are set to the new node.
    This covers line 15 (if self.is_empty(): self.front = self.rear = node).
    """
    queue = LinkedQueue()
    item = 42
    queue.put(item)

    # We can check the internal structure indirectly via get() or by checking state if possible,
    # but the primary check is that get() works and the queue is not empty.
    assert not queue.is_empty()
    assert queue.get() == item

def test_put_on_non_empty_queue_updates_rear_and_next():
    """
    FIX: Testing the specific path in put() where the queue is NOT empty, ensuring the new node is appended to the rear and rear pointer is updated.
    This covers the 'else' branch of put().
    """
    queue = LinkedQueue()
    queue.put(1)
    # Manually inspect the structure to verify the 'else' path logic is followed
    initial_rear = queue.rear
    initial_next = initial_rear.next

    queue.put(2)

    # Check that the old rear points to the new node
    assert initial_rear.next is not None
    assert initial_rear.next.data == 2
    # Check that the queue's rear pointer is updated to the new node
    assert queue.rear is initial_rear.next
    assert queue.rear.data == 2

def test_get_order_preservation_with_various_types():
    """
    FIX: Testing get() multiple times to ensure FIFO order is strictly maintained across different data types.
    This validates the core queue functionality.
    """
    queue = LinkedQueue()
    queue.put