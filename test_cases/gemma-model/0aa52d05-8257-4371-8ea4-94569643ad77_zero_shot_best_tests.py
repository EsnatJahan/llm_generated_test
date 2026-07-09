from collections.abc import Iterable
import pytest
from source_module import QueueByTwoStacks

def test_init_default():
    """Test initialization with no iterable provided."""
    queue = QueueByTwoStacks()
    assert queue.__repr__() == 'Queue(())'
    assert len(queue) == 0
    assert queue.__len__() == 0

def test_init_with_list():
    """Test initialization with a list of integers."""
    data = [10, 20, 30]
    queue = QueueByTwoStacks(data)
    # Based on doctest: Queue((10, 20, 30))
    assert queue.__repr__() == 'Queue((10, 20, 30))'
    assert len(queue) == 3

def test_init_with_generator():
    """Test initialization with a generator expression."""
    data = (i**2 for i in range(1, 4))  # (1, 4, 9)
    queue = QueueByTwoStacks(data)
    # Based on doctest: Queue((1, 4, 9))
    assert queue.__repr__() == 'Queue((1, 4, 9))'
    assert len(queue) == 3

def test_len_empty():
    """Test the length of an empty queue."""
    queue = QueueByTwoStacks()
    assert len(queue) == 0

def test_len_with_elements():
    """Test the length of a queue initialized with elements."""
    data = [1, 2, 3, 4]
    queue = QueueByTwoStacks(data)
    assert len(queue) == 4

def test_len_after_puts():
    """Test the length after adding elements via put."""
    queue = QueueByTwoStacks()
    queue.put(10)
    queue.put(20)
    assert len(queue) == 2

def test_repr_empty():
    """Test the __repr__ of an empty queue."""
    queue = QueueByTwoStacks()
    assert str(queue) == 'Queue(())'

def test_repr_with_elements():
    """Test the __repr__ of a queue initialized with elements."""
    data = [10, 20, 30]
    queue = QueueByTwoStacks(data)
    # Based on doctest: Queue((10, 20, 30))
    assert str(queue) == 'Queue((10, 20, 30))'

def test_put_single_item():
    """Test putting a single item into the queue."""
    queue = QueueByTwoStacks()
    queue.put(10)
    # Based on doctest: Queue((10,))
    assert queue.__repr__() == 'Queue((10,))'
    assert len(queue) == 1

def test_put_multiple_items():
    """Test putting multiple items into the queue."""
    queue = QueueByTwoStacks()
    queue.put(10)
    queue.put(20)
    # Based on doctest: Queue((10, 20))
    assert queue.__repr__() == 'Queue((10, 20))'
    assert len(queue) == 2

def test_get_from_initial_data():
    """Test getting elements from a queue initialized with data."""
    data = [10, 20, 30]
    queue = QueueByTwoStacks(data)
    
    # First get should be the first element added (10)
    assert queue.get() == 10
    
    # After first get, the queue state should reflect the remaining elements
    # The internal state management is complex, we rely on the sequence from doctest
    
    # Second get should be 20
    assert queue.get() == 20
    
    # Third get should be 30
    assert queue.get() == 30
    
    # Queue should now be empty
    assert len(queue) == 0

def test_get_with_interleaved_put():
    """Test the complex sequence of get and put operations."""
    queue = QueueByTwoStacks()
    
    # Initial state: empty
    
    queue.put(10)  # _stack1 = [10], _stack2 = []
    queue.put(20)  # _stack1 = [10, 20