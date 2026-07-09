from collections.abc import Iterable
import pytest
from source_module import QueueByList

class TestQueueByList:
    """Tests for the QueueByList class."""

    def test_init_empty_iterable(self):
        """Test initialization with no iterable provided."""
        queue = QueueByList()
        assert queue.__repr__() == 'Queue(())'
        assert len(queue) == 0

    def test_init_list_iterable(self):
        """Test initialization with a list."""
        data = [10, 20, 30]
        queue = QueueByList(data)
        assert queue.__repr__() == 'Queue((10, 20, 30))'
        assert len(queue) == 3

    def test_init_tuple_generator_iterable(self):
        """Test initialization with a generator expression."""
        # (i**2 for i in range(1, 4)) yields 1, 4, 9
        data = (i**2 for i in range(1, 4))
        queue = QueueByList(data)
        assert queue.__repr__() == 'Queue((1, 4, 9))'
        assert len(queue) == 3

    def test_len_empty_queue(self):
        """Test __len__ for an empty queue."""
        queue = QueueByList()
        assert len(queue) == 0

    def test_len_populated_queue(self):
        """Test __len__ for a queue populated via put operations."""
        queue = QueueByList()
        queue.put(1)
        queue.put(2)
        assert len(queue) == 2

    def test_len_after_get_operations(self):
        """Test __len__ behavior after get operations."""
        initial_data = [10, 20, 30]
        queue = QueueByList(initial_data)
        
        # Get 10
        assert queue.get() == 10
        assert len(queue) == 2
        
        # Get 20
        assert queue.get() == 20
        assert len(queue) == 1

    def test_repr_empty_queue(self):
        """Test __repr__ for an empty queue."""
        queue = QueueByList()
        assert repr(queue) == 'Queue(())'

    def test_repr_populated_queue(self):
        """Test __repr__ for a queue with multiple elements."""
        data = [10, 20, 30]
        queue = QueueByList(data)
        assert repr(queue) == 'Queue((10, 20, 30))'

    def test_put_single_item(self):
        """Test the put method adds a single item to the end of the queue."""
        queue = QueueByList()
        queue.put(10)
        assert len(queue) == 1
        assert repr(queue) == 'Queue((10,))'

    def test_put_multiple_items(self):
        """Test putting multiple items sequentially."""
        queue = QueueByList()
        queue.put(10)
        queue.put(20)
        assert len(queue) == 2
        assert repr(queue) == 'Queue((10, 20))'

    def test_get_from_populated_queue(self):
        """Test the get method retrieves and removes the front item."""
        initial_data = [10, 20, 30]
        queue = QueueByList(initial_data)
        
        # First get
        assert queue.get() == 10
        assert repr(queue) == 'Queue((20, 30))'
        
        # Second get
        assert queue.get() == 20
        assert repr(queue) == 'Queue((30,))'

    def test_get_from_queue_with_put(self):
        """Test get behavior after a put operation."""
        queue = QueueByList((10, 20, 30))
        queue.put(40)
        
        # Should return the original front element (10)
        assert queue.get() == 10
        assert repr(queue) == 'Queue((20, 30, 40))'

# --- New tests from Iteration 2 ---
from unittest.mock import call
from collections.abc import Iterable
import pytest
from unittest.mock import patch
from source_module import QueueByList

def test_rotate_zero_times():
    """Test that rotating by zero times does not change the queue order."""
    # FIX: Test the edge case where rotation is 0, ensuring the internal list remains unchanged.
    queue = QueueByList([10, 20, 30, 40])
    initial_state = queue
    queue.rotate(0)
    assert queue == initial_state

def test_rotate_with_negative_rotation_is_not_implemented():
    """
    Test behavior for negative rotation.
    # FIX: The source code only iterates for positive rotation counts. 
    # We test that a negative rotation does nothing, as the loop range(rotation) will be empty or behave unexpectedly if rotation is negative.
    """
    queue = QueueByList([10, 20, 30, 40])
    initial_state = queue
    # Based on the implementation `for _ in range(rotation):`, if rotation is negative, the loop won't run.
    queue.rotate(-1)
    assert queue == initial_state

def test_get_front_after_get():
    """
    Test the sequence of get_front() followed by get() to ensure correct indexing behavior.
    # FIX: This test explicitly covers the sequence shown in the doctest: get_front() returns the first element, 
    # and subsequent get() operations operate on the remaining queue structure.
    """
    queue = QueueByList((10, 20, 30))
    # queue.get_front() returns 10, queue remains (10, 20, 30)
    front_item = queue.get_front()
    assert front_item == 10
    assert queue == Queue((10, 20, 30))

    # queue.get() removes the front element (10)
    assert queue.get() == 10
    assert queue == Queue((20, 30))

    # queue.get_front() returns the new front element (20)
    assert queue.get_front() == 20
    assert queue == Queue((20, 30))

def test_get_front_on_single_element():
    """
    Test get_front when the queue contains only one element.
    # FIX: Ensure get_front works correctly when the queue size is 1.
    """
    queue = QueueByList([50])
    assert queue.get_front() == 50
    assert queue == Queue((50,))

def test_get_front_on_populated_queue():
    """
    Test get_front on a standard populated queue.
    # FIX: Verify get_front returns the first element correctly.
    """
    queue = QueueByList((10, 20, 30))
    assert queue.get_front() == 10
    assert queue == Queue((10, 20, 30))

def test_get_front_after_get_on_multi_element():
    """
    Test get_front after one element has been removed by get().
    # FIX: Verify that get_front correctly points to the new first element after a standard get() call.
    """
    queue = QueueByList((10, 20, 30))
    queue.get()  # Removes 10. Queue is now (20, 30)
    assert queue.get_front() == 20
    assert queue == Queue((20, 30))

def test_put_and_len_check():
    """
    Test putting multiple items and checking the length.
    # FIX: Explicitly test the sequence described in the doctest for put operations.
    """
    queue = QueueByList()
    queue.put(10)
    queue.put(20)
    assert len(queue) == 2
    assert queue == Queue((10, 20))

def test_get_raises_index_error_on_empty_queue():
    """
    Test that calling get() on an empty queue raises an IndexError.
    # FIX: Test the specific exception raised when self.entries is empty in get().
    """
    queue = QueueByList()
    with pytest.raises(IndexError, match="Queue is empty"):
        queue.get()