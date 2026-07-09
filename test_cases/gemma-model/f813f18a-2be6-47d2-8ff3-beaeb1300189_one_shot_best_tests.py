import itertools
import pytest
from source_module import PriorityQueue, PriorityQueueNode

def test_priority_queue_initialization_empty():
    """Test initialization of an empty priority queue."""
    pq = PriorityQueue()
    assert pq.size() == 0
    assert pq.__repr__() == "PriorityQueue([])"

def test_priority_queue_initialization_with_items_and_priorities():
    """Test initialization with items and explicit priorities."""
    items = [10, 20, 30]
    priorities = [5, 1, 10]
    pq = PriorityQueue(items=items, priorities=priorities)
    assert pq.size() == 3
    # Check internal structure based on push logic (lowest priority first)
    # Node(10, 5), Node(20, 1), Node(30, 10)
    # After push(10, 5): [Node(10, 5)]
    # After push(20, 1): [Node(20, 1), Node(10, 5)] (20 has lower priority)
    # After push(30, 10): [Node(20, 1), Node(10, 5), Node(30, 10)] (30 has higher priority than 10, so it goes to the end)
    assert pq.priority_queue_list[0].data == 20
    assert pq.priority_queue_list[1].data == 10
    assert pq.priority_queue_list[2].data == 30
    assert pq.__repr__() == "PriorityQueue([PriorityQueueNode(data=20, priority=1), PriorityQueueNode(data=10, priority=5), PriorityQueueNode(data=30, priority=10)])"

def test_priority_queue_initialization_default_priority():
    """Test initialization when only items are provided (priority defaults to item value)."""
    items = [10, 5, 20]
    pq = PriorityQueue(items=items)
    assert pq.size() == 3
    # Node(10, 10), Node(5, 5), Node(20, 20)
    # Push 10 (p=10): [Node(10, 10)]
    # Push 5 (p=5): [Node(5, 5), Node(10, 10)] (5 has lower priority)
    # Push 20 (p=20): [Node(5, 5), Node(10, 10), Node(20, 20)] (20 has higher priority than 10, so it goes to the end)
    assert pq.priority_queue_list[0].data == 5
    assert pq.priority_queue_list[1].data == 10
    assert pq.priority_queue_list[2].data == 20
    assert pq.__repr__() == "PriorityQueue([PriorityQueueNode(data=5, priority=5), PriorityQueueNode(data=10, priority=10), PriorityQueueNode(data=20, priority=20)])"

def test_priority_queue_size():
    """Test the size method after initialization and pushes."""
    pq = PriorityQueue()
    assert pq.size() == 0

    pq.push(1, 10)
    assert pq.size() == 1

    pq.push(2, 5)
    assert pq.size() == 2

    popped_data = pq.pop()
    assert popped_data == 2
    assert pq.size() == 1

def test_priority_queue_push_new_smallest_priority():
    """Test pushing an item with a priority lower than all existing priorities."""
    pq = PriorityQueue()
    pq.push(100, 100)  # [Node(100, 100)]
    pq.push(50, 50)    # [Node(50, 50), Node(100, 100)]
    
    # Push 10, priority 1
    pq.push(10, 1) 
    
    # 1 should be the smallest priority, so it should be inserted at the beginning
    assert pq.size() == 3