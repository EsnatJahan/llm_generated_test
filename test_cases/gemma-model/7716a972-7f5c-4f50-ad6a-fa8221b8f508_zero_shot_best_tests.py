from abc import ABCMeta, abstractmethod
import pytest
from source_module import ArrayQueue, LinkedListQueue

class TestArrayQueue:
    """Tests for the ArrayQueue class."""

    def test_array_queue_initialization(self):
        """Test initialization of ArrayQueue with default capacity."""
        queue = ArrayQueue()
        assert len(queue) == 0
        assert queue.is_empty() is True

    def test_array_queue_initialization_with_capacity(self):
        """Test initialization of ArrayQueue with a specific capacity."""
        capacity = 5
        queue = ArrayQueue(capacity=capacity)
        assert len(queue) == 0
        assert queue.is_empty() is True
        # Check internal state indirectly if possible, or rely on behavior
        assert queue._array == [None] * capacity

    def test_array_queue_enqueue_and_size(self):
        """Test enqueuing items and checking the size."""
        queue = ArrayQueue(capacity=3)
        queue.enqueue(10)
        assert len(queue) == 1
        assert queue.is_empty() is False

        queue.enqueue(20)
        assert len(queue) == 2

    def test_array_queue_peek(self):
        """Test peeking the front element."""
        queue = ArrayQueue(capacity=3)
        queue.enqueue(100)
        queue.enqueue(200)
        
        assert queue.peek() == 100
        assert len(queue) == 2 # Peek should not change size

    def test_array_queue_dequeue(self):
        """Test dequeuing items and checking the returned value and size."""
        queue = ArrayQueue(capacity=3)
        queue.enqueue(10)
        queue.enqueue(20)
        
        dequeued_value = queue.dequeue()
        assert dequeued_value == 10
        assert len(queue) == 1
        
        dequeued_value_2 = queue.dequeue()
        assert dequeued_value_2 == 20
        assert len(queue) == 0
        assert queue.is_empty() is True

    def test_array_queue_dequeue_on_empty(self):
        """Test dequeue operation on an empty queue raises IndexError."""
        queue = ArrayQueue(capacity=5)
        with pytest.raises(IndexError, match="Queue is empty"):
            queue.dequeue()

    def test_array_queue_peek_on_empty(self):
        """Test peek operation on an empty queue raises IndexError."""
        queue = ArrayQueue(capacity=5)
        with pytest.raises(IndexError, match="Queue is empty"):
            queue.peek()

    def test_array_queue_iteration(self):
        """Test iteration over an empty ArrayQueue."""
        queue = ArrayQueue(capacity=5)
        assert list(queue) == []

        queue.enqueue(1)
        queue.enqueue(2)
        
        # Iteration should yield elements in FIFO order (front to rear)
        assert list(queue) == [1, 2]

    def test_array_queue_iteration_after_dequeue(self):
        """Test iteration after some dequeues."""
        queue = ArrayQueue(capacity=5)
        queue.enqueue(1)
        queue.enqueue(2)
        queue.dequeue() # Removes 1
        
        assert list(queue) == [2]
        queue.dequeue() # Removes 2
        
        assert list(queue) == []

    def test_array_queue_expansion(self):
        """Test the _expand method when capacity is reached."""
        queue = ArrayQueue(capacity=2)
        queue.enqueue(1)
        queue.enqueue(2)
        
        # Check initial state (size 2, array length 2)
        assert len(queue) == 2
        assert len(queue._array) == 2

        # Enqueue a third item, should trigger expansion
        queue.enqueue(3)
        
        # Check if expansion occurred (new array length should be larger)
        assert len(queue._array) > 2
        assert len(queue) == 3
        assert queue._array[2] == 3 # Check the newly added element
        assert queue._array[0] == 1 # Check old elements are preserved

class TestLinkedListQueue:
    """Tests for the LinkedListQueue class."""