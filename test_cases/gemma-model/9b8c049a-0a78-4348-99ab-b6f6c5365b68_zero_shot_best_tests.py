from dataclasses import dataclass, field
from __future__ import annotations
from collections import deque
import pytest
from source_module import StackWithQueues

def test_initial_state():
    """Test that the stack starts empty."""
    stack = StackWithQueues()
    assert stack.peek() is None

def test_push_single_element():
    """Test pushing a single element."""
    stack = StackWithQueues()
    stack.push(1)
    # After push(1): main_queue should be [1], temp_queue should be [] (due to swap)
    assert stack.pop() == 1
    assert stack.peek() is None

def test_push_multiple_elements_simple_case():
    """Test pushing multiple elements and verifying the order."""
    stack = StackWithQueues()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    
    # Based on doctest trace:
    # push(1): main=[1], temp=[] -> swap -> main=[], temp=[1]
    # push(2): temp=[2]. main is empty. main=[2], temp=[] -> swap -> main=[], temp=[2]
    # push(3): temp=[3]. main is empty. main=[3], temp=[] -> swap -> main=[], temp=[3]
    # Wait, the implementation logic is:
    # push(1): temp=[1]. main=[1]. temp=[] -> swap: main=[1], temp=[] (Incorrect based on implementation)
    # Let's trace the actual implementation:
    # Initial: main=[], temp=[]
    # push(1): temp=[1]. while main: (False). main, temp = temp, main => main=[1], temp=[]
    # push(2): temp=[2]. while main: temp.append(1). temp=[2, 1]. main=[], temp=[2, 1] -> swap: main=[2, 1], temp=[]
    # push(3): temp=[3]. while main: temp.append(2). temp=[3, 2]. main=[1]. temp=[3, 2, 1] -> swap: main=[3, 2, 1], temp=[]
    
    # Let's re-read the implementation logic carefully:
    # def push(self, item: int) -> None:
    #     self.temp_queue.append(item)
    #     while self.main_queue:
    #         self.temp_queue.append(self.main_queue.popleft())
    #     self.main_queue, self.temp_queue = self.temp_queue, self.main_queue

    # Trace with [1, 2, 3]:
    # Start: main=[], temp=[]
    # 1. push(1): temp=[1]. while main (False). main, temp = [1], []
    # 2. push(2): temp=[2]. while main ([1]): temp.append(1). temp=[2, 1]. main=[]. temp=[2, 1] -> swap: main=[2, 1], temp=[]
    # 3. push(3): temp=[3]. while main ([2, 1]): temp.append(2). temp=[3, 2]. main=[1]. temp=[3, 2, 1] -> swap: main=[3, 2, 1], temp=[]
    
    # Expected state after push(1), push(2), push(3): main_queue should be deque([3, 2, 1])
    
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.peek() is None

def test_doctest_sequence_verification():
    """Verify the sequence of operations described in the docstring."""
    stack = StackWithQueues()
    
    # stack.push(1)
    stack.push(1)
    assert stack.peek() == 1
    
    # stack.push(2)
    stack.push(2)
    # State should be [2, 1] (based on trace above)
    assert stack.peek() == 2
    
    # stack.push(3)
    stack.push(3)
    # State should be [3, 2, 1]
    assert stack.peek() == 3
    
    # stack.peek() -> 3
    assert stack.peek() == 3
    
    # stack.pop() -> 3