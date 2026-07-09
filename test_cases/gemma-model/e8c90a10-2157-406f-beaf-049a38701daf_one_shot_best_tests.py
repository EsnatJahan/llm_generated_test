import pytest
from source_module import CircularQueue

def test_initialization():
    """Test the initialization of CircularQueue with a specific capacity."""
    n = 3
    cq = CircularQueue(n)
    assert cq.n == n
    assert len(cq) == 0
    assert cq.is_empty() is True
    assert cq.array == [None] * n
    assert cq.front == 0
    assert cq.rear == 0
    assert cq.size == 0

def test_len_and_is_empty_initial_state():
    """Test the length and empty status of a newly created queue."""
    cq = CircularQueue(5)
    assert len(cq) == 0
    assert cq.is_empty() is True

def test_first_on_empty_queue():
    """Test that first() returns False when the queue is empty."""
    cq = CircularQueue(5)
    assert cq.first() is False

def test_enqueue_single_element():
    """Test enqueuing a single element and checking size and first element."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    assert len(cq) == 1
    assert cq.is_empty() is False
    assert cq.first() == "A"
    # Based on doctest: (cq.size, cq.first()) should be (1, 'A')

def test_enqueue_multiple_elements_sequential():
    """Test enqueuing multiple elements sequentially and checking array state."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    cq.enqueue("B")
    assert len(cq) == 2
    assert cq.array == ['A', 'B', None, None, None]
    assert cq.first() == "A"
    # Based on doctest: (cq.size, cq.first()) should be (2, 'A')

def test_enqueue_wrapping_around():
    """Test enqueuing elements until the rear wraps around the array."""
    cq = CircularQueue(3)
    cq.enqueue("A")  # rear=1
    cq.enqueue("B")  # rear=2
    assert cq.array == ['A', 'B', None]
    
    # Enqueueing the third element should wrap to index 0 (front)
    cq.enqueue("C") # rear=(2+1)%3 = 0
    assert cq.array == ['A', 'B', 'C']
    assert len(cq) == 3
    assert cq.first() == "A"
    # Check if front/rear logic is maintained (front should still be 0 if dequeue hasn't happened)

def test_enqueue_queue_full_boundary():
    """Test that enqueue raises an exception when the queue is full."""
    cq = CircularQueue(2)
    cq.enqueue("X")
    cq.enqueue("Y")
    
    with pytest.raises(Exception, match="QUEUE IS FULL"):
        cq.enqueue("Z")

def test_dequeue_underflow_on_empty_queue():
    """Test that dequeue raises an exception when the queue is empty."""
    cq = CircularQueue(5)
    with pytest.raises(Exception, match="UNDERFLOW"):
        cq.dequeue()

def test_dequeue_single_element():
    """Test dequeuing the only element in the queue."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    
    dequeued_item = cq.dequeue()
    assert dequeued_item == "A"
    assert len(cq) == 0
    assert cq.is_empty() is True
    # After dequeue, front should move to 1, rear should be 1 (or 0 if size=0)
    assert cq.front == 1
    assert cq.rear == 1 # Rear remains where it was after enqueue, as size is 0

def test_dequeue_multiple_elements_sequence():
    """Test dequeuing multiple elements in sequence."""
    cq = CircularQueue(5)
    cq.enqueue("A")
    cq.enqueue("B")
    cq.enqueue("C") # Array: ['A', 'B', 'C', None, None], front=0, rear=3

    # Dequeue "A"
    dequeued_a = cq.dequeue()
    assert dequeued_a == "A"
    assert len(cq) == 2
    assert cq.first()