import pytest
from source_module import OrderedStack

def test_initialization():
    """Test that an OrderedStack is initialized as empty."""
    stack = OrderedStack()
    assert stack.is_empty() is True
    assert stack.size() == 0

def test_is_empty_after_push():
    """Test is_empty returns False after pushing an item."""
    stack = OrderedStack()
    stack.push_t(10)
    assert stack.is_empty() is False
    assert stack.size() == 1

def test_push_t_behavior():
    """Test the behavior of the internal push_t method."""
    stack = OrderedStack()
    stack.push_t(1)
    stack.push_t(2)
    assert stack.size() == 2
    # Since push_t just appends, the order should be [1, 2] (bottom to top)
    assert stack.peek() == 2

def test_pop_on_empty_stack_raises_error():
    """Test that popping from an empty stack raises an IndexError."""
    stack = OrderedStack()
    with pytest.raises(IndexError, match="Stack is empty"):
        stack.pop()

def test_pop_and_size_normal_case():
    """Test standard push and pop operations."""
    stack = OrderedStack()
    stack.push_t(10)
    stack.push_t(20)
    assert stack.size() == 2
    assert stack.pop() == 20
    assert stack.size() == 1
    assert stack.pop() == 10
    assert stack.is_empty() is True
    assert stack.size() == 0

def test_peek_behavior():
    """Test the peek method returns the top element without removing it."""
    stack = OrderedStack()
    stack.push_t(5)
    assert stack.peek() == 5
    assert stack.size() == 1
    stack.push_t(15)
    assert stack.peek() == 15
    assert stack.size() == 2

def test_push_with_larger_item_than_peek():
    """Test push when the new item is greater than the current peek (should use push_t)."""
    stack = OrderedStack()
    stack.push_t(10)  # Stack: [10]
    
    # Push 20 (20 > 10, so it should use push_t)
    stack.push(20)
    
    # Expected stack: [10, 20] (10 at bottom, 20 at top)
    assert stack.size() == 2
    assert stack.peek() == 20
    
    # Verify pop order
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert stack.is_empty() is True

def test_push_with_smaller_item_than_peek_reordering():
    """Test push when the new item is smaller than the current peek (should reorder)."""
    stack = OrderedStack()
    stack.push_t(20)  # Stack: [20]
    
    # Push 10 (10 < 20, so it should reorder)
    stack.push(10)
    
    # Expected stack: [10, 20] (10 at bottom, 20 at top)
    assert stack.size() == 2
    assert stack.peek() == 20
    
    # Verify pop order
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert stack.is_empty() is True

def test_push_with_equal_item_than_peek():
    """Test push when the new item is equal to the current peek (should use push_t based on logic)."""
    stack = OrderedStack()
    stack.push_t(10)  # Stack: [10]
    
    # Push 10 (10 is not > peek(10), so it enters the else block)
    # The condition is: if self.is_empty() or item > self.peek(): self.push_t(item)
    # Since 10 is not > 10, it enters the else block.
    # The else block checks: while item < self.

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import OrderedStack

def test_push_with_smaller_item_than_peek_triggers_pop_and_repush():
    # FIX: This test covers the 'else' branch of push, specifically the 'while' loop
    # where the new item is smaller than the peek, requiring popping elements
    # from the main stack and pushing them back onto a temporary stack.
    stack = OrderedStack()
    stack.push(10)  # Stack: [10]
    stack.push(5)   # Should trigger pop(10), push(5), push(10)
    # Expected sequence:
    # 1. item=5, peek=10. 5 < 10. Pop 10. temp_stack=[10]. stack=[]
    # 2. item=5, peek=empty (or check logic). Loop terminates.
    # 3. push(5). stack=[5]
    # 4. push(10) from temp_stack. stack=[5, 10]
    
    assert stack.size() == 2
    assert stack.pop() == 5
    assert stack.pop() == 10
    assert stack.is_empty()


def test_push_with_smaller_item_than_peek_multiple_elements():
    # FIX: Test the 'else' branch with multiple elements to ensure the while loop
    # correctly empties the main stack and rebuilds it in the correct order.
    stack = OrderedStack()
    stack.push(30)  # Stack: [30]
    stack.push(20)  # Should trigger pop(30), push(20), push(30)
    # Expected sequence:
    # 1. item=20, peek=30. 20 < 30. Pop 30. temp_stack=[30]. stack=[]
    # 2. Loop terminates (stack is empty).
    # 3. push(20). stack=[20]
    # 4. push(30) from temp_stack. stack=[20, 30]
    
    assert stack.size() == 2
    assert stack.pop() == 20
    assert stack.pop() == 30
    assert stack.is_empty()


def test_push_to_empty_stack_uses_push_t():
    # FIX: This tests the first condition in push: self.is_empty() is True.
    # It should directly call push_t.
    stack = OrderedStack()
    stack.push(42)
    assert stack.size() == 1
    assert stack.peek() == 42


def test_push_with_larger_item_than_peek_uses_push_t():
    # FIX: This tests the first condition in push: item > self.peek().
    # It should directly call push_t.
    stack = OrderedStack()
    stack.push(10)  # Stack: [10]
    stack.push(20)  # 20 > 10. Should use push_t.
    assert stack.size() == 2
    assert stack.peek() == 20


def test_pop_on_empty_stack_raises_error():
    # This test is already passing, but kept for completeness as it tests error handling.
    stack = OrderedStack()
    with pytest.raises(IndexError, match="Stack is empty"):
        stack.pop()


def test_peek_behavior():
    # This test is already passing, but kept for completeness.
    stack = OrderedStack()
    stack.push(1)
    assert stack.peek() == 1
    stack.push(2)
    assert stack.peek() == 2


def test_size_behavior():
    # This test is already passing, but kept for completeness.
    stack = OrderedStack()
    assert stack.is_empty()
    assert stack.size() == 0
    stack.push(1)
    assert stack.size() == 1
    stack.push(2)
    assert stack.size() == 2