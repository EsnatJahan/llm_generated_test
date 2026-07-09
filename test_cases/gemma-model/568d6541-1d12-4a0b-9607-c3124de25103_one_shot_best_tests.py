import pytest
from source_module import OrderedStack

def test_initialization():
    """Test that an OrderedStack is initialized as empty."""
    stack = OrderedStack()
    assert stack.is_empty() is True
    assert stack.size() == 0

def test_is_empty_on_empty_stack():
    """Test is_empty returns True when the stack is empty."""
    stack = OrderedStack()
    assert stack.is_empty() is True

def test_is_empty_on_non_empty_stack():
    """Test is_empty returns False when the stack is not empty."""
    stack = OrderedStack()
    stack.push_t(10)
    assert stack.is_empty() is False

def test_push_t_operation():
    """Test the basic push_t method adds an item to the stack."""
    stack = OrderedStack()
    stack.push_t(5)
    assert stack.size() == 1
    assert stack.peek() == 5

def test_pop_from_non_empty_stack():
    """Test the pop method removes and returns the top item."""
    stack = OrderedStack()
    stack.push_t(10)
    assert stack.pop() == 10
    assert stack.is_empty() is True

def test_pop_on_empty_stack_raises_index_error():
    """Test that pop raises an IndexError when called on an empty stack."""
    stack = OrderedStack()
    with pytest.raises(IndexError) as excinfo:
        stack.pop()
    assert "Stack is empty" in str(excinfo.value)

def test_peek_on_non_empty_stack():
    """Test the peek method returns the top item without removing it."""
    stack = OrderedStack()
    stack.push_t(20)
    assert stack.peek() == 20
    assert stack.size() == 1

def test_peek_on_empty_stack_raises_index_error():
    """Test that peek raises an IndexError when called on an empty stack (based on implementation)."""
    # Note: The provided implementation for peek accesses self.items[len(self.items) - 1],
    # which will raise IndexError if self.items is empty.
    stack = OrderedStack()
    with pytest.raises(IndexError):
        stack.peek()

def test_push_with_larger_item():
    """Test push when the new item is larger than the current peek (should use push_t)."""
    stack = OrderedStack()
    stack.push_t(10)
    # Current peek is 10
    stack.push(20)
    # Expected: [10, 20] (10 at bottom, 20 at top)
    assert stack.size() == 2
    assert stack.peek() == 20
    
    # Verify order by popping
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert stack.is_empty() is True

def test_push_with_smaller_item_reordering():
    """Test push when the new item is smaller than the current peek (should reorder)."""
    stack = OrderedStack()
    stack.push_t(20) # Stack: [20]
    stack.push_t(10) # Stack: [20, 10] (10 is peek)
    
    # Push 5. 5 < 10. Should pop 10, push 5, push 10 back.
    stack.push(5)
    # Expected final state: [20, 10, 5] (5 at top)
    assert stack.size() == 3
    assert stack.peek() == 5
    
    # Verify order by popping
    assert stack.pop() == 5
    assert stack.pop() == 10
    assert stack.pop() == 20
    assert stack.is_empty() is True

def test_push_with_equal_item():
    """Test push when the new item is equal to the current peek (should use reordering logic)."""
    stack = OrderedStack()
    stack.push_t(10) # Stack: [10]
    
    # Push 10. 10 is not > peek (10), so it enters the else block.
    # while item <

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import OrderedStack

def test_push_main_when_item_is_greater_than_peek():
    # FIX: Test the branch where item > self.peek() which should call push_t directly.
    stack = OrderedStack()
    stack.push_t(10)  # Initial state: items = [10]
    
    # Pushing 20 (20 > 10) should call push_t(20)
    stack.push(20)
    
    # Expected state: items = [10, 20] (10 at bottom, 20 at top)
    assert stack.size() == 2
    assert stack.peek() == 20
    
    # Verify internal structure if possible (by popping)
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert stack.is_empty()

def test_push_main_when_item_is_smaller_than_peek_and_temp_stack_is_built():
    # FIX: Test the branch where item < self.peek() and the loop executes, building a temp stack.
    stack = OrderedStack()
    stack.push_t(10)  # items = [10]
    
    # Pushing 5 (5 < 10) should trigger the loop:
    # 1. pop 10, push to temp_stack. temp_stack = [10]
    # 2. item (5) < peek (10). Loop continues.
    # 3. pop 10 from temp_stack, push to main stack. main_stack = [10]
    # 4. item (5) < peek (10). Loop continues.
    # 5. pop 10 from temp_stack, push to main stack. main_stack = [10, 10] (Wait, this logic is complex)
    
    # Let's trace the logic for push(5) on stack=[10]:
    # 1. item=5, peek=10. 5 < 10.
    # 2. while 5 < 10 and not empty:
    #    a. temp_stack.push_t(stack.pop()) -> stack.pop() returns 10. temp_stack = [10]. stack = []
    # 3. Loop terminates (5 is not < peek() of empty stack, or stack is empty).
    # 4. self.push_t(item) -> stack.push_t(5). stack = [5]
    # 5. while not temp_stack.is_empty():
    #    a. self.push_t(temp_stack.pop()) -> temp_stack.pop() returns 10. stack.push_t(10). stack = [5, 10]
    
    stack.push(5)
    
    # Expected state: items = [5, 10] (5 at bottom, 10 at top)
    assert stack.size() == 2
    assert stack.peek() == 10
    
    # Verify order by popping
    assert stack.pop() == 10
    assert stack.pop() == 5
    assert stack.is_empty()

def test_push_main_when_item_is_equal_to_peek():
    # FIX: Test the boundary condition where item == self.peek().
    # The condition is `while item < self.peek()`. If item == peek, the loop should be skipped.
    stack = OrderedStack()
    stack.push_t(10)  # items = [10]
    
    # Pushing 10 (10 == 10) should fall into the 'else' block, skip the while loop, and push 10.
    stack.push(10)
    
    # Expected state: items = [10, 10]
    assert stack.size() == 2
    assert stack.peek() == 10
    
    # Verify order by popping
    assert stack.pop() == 10
    assert stack.pop() == 10
    assert stack.is_empty()