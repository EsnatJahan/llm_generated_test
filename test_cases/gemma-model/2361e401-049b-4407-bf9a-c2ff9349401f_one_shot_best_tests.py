from collections.abc import Iterable
import pytest
from source_module import QueueByList

def test_queue_by_list_initialization_empty():
    """Test initialization with no iterable."""
    queue = QueueByList()
    assert queue.__repr__() == 'Queue(())'
    assert len(queue) == 0

def test_queue_by_list_initialization_list():
    """Test initialization with a list of integers."""
    initial_list = [10, 20, 30]
    queue = QueueByList(initial_list)
    assert queue.__repr__() == 'Queue((10, 20, 30))'
    assert len(queue) == 3

def test_queue_by_list_initialization_generator():
    """Test initialization with a generator expression."""
    generator = (i**2 for i in range(1, 4))  # (1, 4, 9)
    queue = QueueByList(generator)
    assert queue.__repr__() == 'Queue((1, 4, 9))'
    assert len(queue) == 3

def test_len_empty_queue():
    """Test __len__ for an empty queue."""
    queue = QueueByList()
    assert len(queue) == 0

def test_len_populated_queue():
    """Test __len__ after putting items."""
    queue = QueueByList()
    queue.put(1)
    queue.put(2)
    assert len(queue) == 2

def test_len_after_getting_items():
    """Test __len__ after getting some items."""
    initial_data = [10, 20, 30]
    queue = QueueByList(initial_data)
    
    # Get 10
    queue.get()
    assert len(queue) == 2
    
    # Get 20
    queue.get()
    assert len(queue) == 1

def test_repr_empty_queue():
    """Test __repr__ for an empty queue."""
    queue = QueueByList()
    assert str(queue) == 'Queue(())'

def test_repr_populated_queue():
    """Test __repr__ for a queue with multiple items."""
    initial_data = [10, 20, 30]
    queue = QueueByList(initial_data)
    assert str(queue) == 'Queue((10, 20, 30))'

def test_put_single_item():
    """Test the put method adds a single item correctly."""
    queue = QueueByList()
    queue.put(10)
    assert len(queue) == 1
    assert queue.__repr__() == 'Queue((10,))'

def test_put_multiple_items():
    """Test putting multiple items in sequence."""
    queue = QueueByList()
    queue.put(10)
    queue.put(20)
    assert len(queue) == 2
    assert queue.__repr__() == 'Queue((10, 20))'

def test_get_from_populated_queue():
    """Test the get method retrieves the front item."""
    initial_data = [10, 20, 30]
    queue = QueueByList(initial_data)
    
    # Test first get
    assert queue.get() == 10
    assert queue.__repr__() == 'Queue((20, 30))'
    
    # Test second get
    assert queue.get() == 20
    assert queue.__repr__() == 'Queue((30,))'

def test_get_from_empty_queue_raises_index_error():
    """Test that get raises IndexError when the queue is empty."""
    queue = QueueByList()
    with pytest.raises(IndexError, match="Queue is empty"):
        queue.get()

def test_rotate_once():
    """Test rotate method with a single rotation."""
    initial_data = [10, 20, 30, 40]
    queue = QueueByList(initial_data)
    
    queue.rotate(1)
    # Expected: (20, 30, 40, 10)
    assert queue.__repr__() == 'Queue((20, 30, 40, 10))'
    
    # Verify order by getting elements
    assert queue.get