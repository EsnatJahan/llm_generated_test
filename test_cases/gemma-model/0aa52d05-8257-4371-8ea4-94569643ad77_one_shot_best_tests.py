from collections.abc import Iterable
import pytest
from source_module import QueueByTwoStacks

def test_init_empty():
    """Test initialization with no iterable."""
    queue = QueueByTwoStacks()
    assert queue.__repr__() == 'Queue(())'
    assert len(queue) == 0

def test_init_with_list():
    """Test initialization with a list of integers."""
    data = [10, 20, 30]
    queue = QueueByTwoStacks(data)
    assert queue.__repr__() == 'Queue((10, 20, 30))'
    assert len(queue) == 3

def test_init_with_generator():
    """Test initialization with a generator expression."""
    generator = (i**2 for i in range(1, 4))  # yields 1, 4, 9
    queue = QueueByTwoStacks(generator)
    assert queue.__repr__() == 'Queue((1, 4, 9))'
    assert len(queue) == 3

def test_len_empty():
    """Test __len__ for an empty queue."""
    queue = QueueByTwoStacks()
    assert len(queue) == 0

def test_len_after_puts():
    """Test __len__ after adding elements."""
    queue = QueueByTwoStacks()
    queue.put(1)
    queue.put(2)
    assert len(queue) == 2

def test_len_after_gets_from_initial_data():
    """Test __len__ after consuming elements from an initialized queue."""
    initial_data = [10, 20, 30]
    queue = QueueByTwoStacks(initial_data)
    assert len(queue) == 3
    
    queue.get()
    assert len(queue) == 2
    
    queue.get()
    assert len(queue) == 1

def test_repr_empty():
    """Test __repr__ for an empty queue."""
    queue = QueueByTwoStacks()
    assert str(queue) == 'Queue(())'

def test_repr_with_elements():
    """Test __repr__ for a queue with elements put into stack1."""
    queue = QueueByTwoStacks()
    queue.put(10)
    queue.put(20)
    queue.put(30)
    # Based on implementation: _stack1 = [10, 20, 30], _stack2 = []
    # repr uses tuple(self._stack2[::-1] + self._stack1) -> () + (10, 20, 30)
    assert str(queue) == 'Queue((10, 20, 30))'

def test_put_single_item():
    """Test the put method adds an item to stack1."""
    queue = QueueByTwoStacks()
    queue.put(10)
    # Based on documentation: queue should be Queue((10,))
    assert queue.__repr__() == 'Queue((10,))'
    assert len(queue) == 1

def test_put_multiple_items():
    """Test putting multiple items to stack1."""
    queue = QueueByTwoStacks()
    queue.put(10)
    queue.put(20)
    # Based on documentation: queue should be Queue((10, 20))
    assert queue.__repr__() == 'Queue((10, 20))'
    assert len(queue) == 2

def test_get_from_stack1_only():
    """Test get when stack2 is empty and stack1 has elements."""
    queue = QueueByTwoStacks([10, 20])
    # Initial state: _stack1=[10, 20], _stack2=[]
    
    # First get should move 10 to stack2, then pop 10
    result = queue.get()
    assert result == 10
    # State after first get: _stack1=[20], _stack2=[10]
    assert len(queue) == 1
    assert queue.__repr__() == 'Queue((10, 20))' # stack2[::-1] + stack1 = (10,) + (20,) -> (10, 20)

    # Second get should pop from stack2
    result = queue.get()
    assert result == 20
    # State after second get: _stack1

# --- New tests from Iteration 2 ---
from collections.abc import Iterable
import pytest
from unittest.mock import patch
from source_module import QueueByTwoStacks

def test_init_empty_case():
    """Test initialization with no iterable, expecting an empty queue."""
    # FIX: Ensure initialization handles None correctly by defaulting to an empty list.
    queue = QueueByTwoStacks()
    assert queue == Queue(())
    assert len(queue) == 0

def test_init_with_list_case():
    """Test initialization with a list, expecting the elements to populate stack1."""
    # FIX: Verify that elements from the list are correctly placed in stack1.
    data = [10, 20, 30]
    queue = QueueByTwoStacks(data)
    # Based on __repr__ logic: tuple(self._stack2[::-1] + self._stack1)
    # Since stack2 is empty, it should be tuple(list([10, 20, 30]))
    assert queue == Queue((10, 20, 30))
    assert len(queue) == 3

def test_init_with_generator_case():
    """Test initialization with a generator, expecting elements to populate stack1."""
    # FIX: Verify that elements from a generator are correctly consumed into stack1.
    generator = (i**2 for i in range(1, 4))  # Generates 1, 4, 9
    queue = QueueByTwoStacks(generator)
    # Expected result based on doctest: Queue((1, 4, 9))
    assert queue == Queue((1, 4, 9))
    assert len(queue) == 3

def test_len_empty_case():
    """Test __len__ for an empty queue."""
    # FIX: Verify the length calculation for an empty queue.
    queue = QueueByTwoStacks()
    assert len(queue) == 0

def test_len_after_puts_case():
    """Test __len__ after putting items into the queue (all in stack1)."""
    # FIX: Test the length when items are only added to stack1.
    queue = QueueByTwoStacks()
    queue.put(10)
    queue.put(20)
    assert len(queue) == 2

def test_len_after_gets_from_initial_data_case():
    """Test __len__ after performing operations that reduce the queue size."""
    # FIX: Test the length reduction scenario described in the doctests.
    initial_data = [10, 20, 30]
    queue = QueueByTwoStacks(initial_data)
    
    # Get 10 (from stack1)
    assert queue.get() == 10
    # Get 20 (from stack1)
    assert queue.get() == 20
    # Stack1 is now empty. Stack2 should be empty.
    assert len(queue) == 0

def test_repr_empty_case():
    """Test __repr__ for an empty queue."""
    # FIX: Verify the string representation of an empty queue.
    queue = QueueByTwoStacks()
    assert str(queue) == 'Queue(())'

def test_repr_with_elements_case():
    """Test __repr__ for a queue containing elements in stack1."""
    # FIX: Test __repr__ when elements are only in stack1.
    queue = QueueByTwoStacks([10, 20])
    # Expected: Queue((10, 20))
    assert str(queue) == 'Queue((10, 20))'

def test_put_operation_case():
    """Test the put method, ensuring items are added to stack1."""
    # FIX: Verify that put correctly appends items to stack1.
    queue = QueueByTwoStacks()
    queue.put(10)
    assert queue == Queue((10,))
    assert len(queue) == 1

def test_put_multiple_items_case():
    """Test putting multiple items, ensuring they are correctly ordered in stack1."""
    # FIX: Verify multiple puts result in the correct state for __repr__.
    queue = QueueByTwoStacks()
    queue.put(10)
    queue.put(20)
    queue.put(30)
    # Expected: Queue((10, 20, 30))
    assert queue == Queue((10, 20, 30))