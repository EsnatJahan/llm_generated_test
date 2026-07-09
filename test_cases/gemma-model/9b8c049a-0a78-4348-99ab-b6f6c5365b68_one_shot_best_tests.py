from dataclasses import dataclass, field
from __future__ import annotations
from collections import deque
import pytest
from source_module import StackWithQueues

def test_stack_initial_state():
    """Test that the stack starts empty (peek returns None)."""
    stack = StackWithQueues()
    assert stack.peek() is None

def test_push_and_peek_sequence():
    """Test pushing elements and checking the peek behavior."""
    stack = StackWithQueues()
    stack.push(1)
    assert stack.peek() == 1

    stack.push(2)
    assert stack.peek() == 2

    stack.push(3)
    assert stack.peek() == 3

def test_pop_behavior_order():
    """Test the pop operation retrieves elements in LIFO order."""
    stack = StackWithQueues()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    # pop() should return 3 first
    assert stack.pop() == 3

    # peek() should now show 2
    assert stack.peek() == 2

    # pop() should return 2
    assert stack.pop() == 2

    # peek() should now show 1
    assert stack.peek() == 1

    # pop() should return 1
    assert stack.pop() == 1

    # After all elements are popped, peek should be None
    assert stack.peek() is None

def test_pop_on_empty_stack_raises_error():
    """Test that popping from an empty stack raises an IndexError."""
    stack = StackWithQueues()
    with pytest.raises(IndexError):
        stack.pop()

def test_push_single_element():
    """Test pushing a single element and verifying pop/peek."""
    stack = StackWithQueues()
    stack.push(42)
    assert stack.peek() == 42
    assert stack.pop() == 42
    assert stack.peek() is None