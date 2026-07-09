import pytest
from source_module import CircularQueue

def test_initialization_state():
    """Test that a newly created CircularQueue is initialized correctly."""
    n = 3
    cq = CircularQueue(n)
    assert cq.n == n
    assert cq.size == 0
    assert cq.front == 0
    assert cq.rear == 0
    assert cq.array == [None] * n

def test_len_initial_and_after_enqueue():
    """Test the __len__ method for an empty queue and after enqueuing."""
    cq = CircularQueue(5)
    assert len(cq) == 0

    cq.enqueue("A")
    assert len(cq) == 1

    cq.enqueue("B")
    assert len(cq) == 2

def test_is_empty_initial_and_after_enqueue():
    """Test the is_empty method for an empty queue and after enqueuing."""
    cq = CircularQueue(5)
    assert cq.is_empty() is True

    cq.enqueue("A")
    assert cq.is_empty() is False

def test_first_on_empty_queue():
    """Test the first() method when the queue is empty."""
    cq = CircularQueue(5)
    assert cq.first() is False

def test_first_after_single_enqueue():
    """Test the first() method after one element has been enqueued."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    assert cq.first() == 'A'

def test_enqueue_single_element():
    """Test enqueueing a single element and checking size and first element."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    assert cq.size == 1
    assert cq.first() == 'A'
    # Check array state based on doctest: ['A', None, None, None, None]
    assert cq.array == ['A', None, None, None, None]

def test_enqueue_multiple_elements():
    """Test enqueuing multiple elements and verifying size and front element."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    cq.enqueue("B")
    assert cq.size == 2
    assert cq.first() == 'A'
    # Check array state based on doctest: ['A', 'B', None, None, None]
    assert cq.array == ['A', 'B', None, None, None]

def test_enqueue_wrapping_around():
    """Test enqueueing elements that cause the rear pointer to wrap around the array."""
    cq = CircularQueue(3)
    cq.enqueue(1)  # rear=1
    cq.enqueue(2)  # rear=2
    assert cq.array == [1, 2, None]

    # Enqueueing the third element should wrap to index 0 (rear = (2+1)%3 = 0)
    cq.enqueue(3)
    assert cq.size == 3
    # Front should still be 0, Rear should be 0
    assert cq.front == 0
    assert cq.rear == 0
    # Array should be [1, 2, 3]
    assert cq.array == [1, 2, 3]

def test_enqueue_queue_full_boundary():
    """Test that enqueue raises an exception when the queue is full."""
    cq = CircularQueue(2)
    cq.enqueue(1)
    cq.enqueue(2)  # Queue is now full (size=2, n=2)

    with pytest.raises(Exception, match="QUEUE IS FULL"):
        cq.enqueue(3)

def test_dequeue_underflow_on_empty_queue():
    """Test that dequeue raises an exception when the queue is empty."""
    cq = CircularQueue(5)
    with pytest.raises(Exception, match="UNDERFLOW"):
        cq.dequeue()

def test_dequeue_single_element():
    """Test dequeuing the only element in the queue."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    
    dequeued_value = cq.dequeue()
    
    assert dequeued_value == 'A'
    assert cq.size == 0
    assert cq.is_empty() is True
    # After dequeue, front should move to 1, array[0] should be None
    assert cq.front