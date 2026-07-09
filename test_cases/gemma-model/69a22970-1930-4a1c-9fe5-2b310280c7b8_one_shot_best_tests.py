from abc import ABCMeta, abstractmethod
import pytest
from source_module import ArrayStack, LinkedListStack, AbstractStack

class TestAbstractStack:
    """Tests for the AbstractStack base class."""

    def test_abstract_stack_initialization(self):
        """Test that AbstractStack initializes correctly with an empty state."""
        stack = AbstractStack()
        assert stack.is_empty() is True
        assert len(stack) == 0
        assert str(stack) == 'Top-> '

    def test_abstract_stack_is_empty_after_init(self):
        """Test is_empty returns True immediately after initialization."""
        stack = AbstractStack()
        assert stack.is_empty() is True

    def test_abstract_stack_len_after_init(self):
        """Test __len__ returns 0 for a new stack."""
        stack = AbstractStack()
        assert len(stack) == 0

    def test_abstract_stack_push_and_pop_behavior_is_abstract(self):
        """Test that abstract methods raise NotImplementedError if called directly on AbstractStack."""
        stack = AbstractStack()
        with pytest.raises(TypeError):
            stack.push(10)
        with pytest.raises(TypeError):
            stack.pop()
        with pytest.raises(TypeError):
            stack.peek()

class TestArrayStack:
    """Tests for the ArrayStack implementation."""

    def test_array_stack_initialization(self):
        """Test ArrayStack initialization with default size."""
        stack = ArrayStack()
        assert stack._top == -1
        assert len(stack) == 0
        assert stack.is_empty() is True

    def test_array_stack_initialization_with_size(self):
        """Test ArrayStack initialization with a specific size."""
        size = 5
        stack = ArrayStack(size=size)
        assert stack._top == -1
        assert len(stack) == 0
        assert stack._array == [None] * size

    def test_array_stack_push_and_len(self):
        """Test pushing elements and checking length."""
        stack = ArrayStack(size=3)
        stack.push(10)
        assert stack._top == 0
        assert len(stack) == 1
        assert stack._array[0] == 10

        stack.push(20)
        assert stack._top == 1
        assert len(stack) == 2
        assert stack._array[1] == 20

    def test_array_stack_peek(self):
        """Test peek functionality on a non-empty ArrayStack."""
        stack = ArrayStack(size=3)
        stack.push(100)
        stack.push(200)
        
        assert stack.peek() == 200
        assert stack._top == 1 # Top should not change

    def test_array_stack_pop(self):
        """Test pop functionality on a non-empty ArrayStack."""
        stack = ArrayStack(size=3)
        stack.push(10)
        stack.push(20)
        
        popped_value = stack.pop()
        assert popped_value == 20
        assert stack._top == 0
        assert len(stack) == 1
        assert stack._array[0] == 10

        popped_value_2 = stack.pop()
        assert popped_value_2 == 10
        assert stack._top == -1
        assert len(stack) == 0
        assert stack.is_empty() is True

    def test_array_stack_pop_on_empty_raises_index_error(self):
        """Test that pop raises IndexError when the stack is empty."""
        stack = ArrayStack()
        with pytest.raises(IndexError, match="Stack is empty"):
            stack.pop()

    def test_array_stack_peek_on_empty_raises_index_error(self):
        """Test that peek raises IndexError when the stack is empty."""
        stack = ArrayStack()
        with pytest.raises(IndexError, match="Stack is empty"):
            stack.peek()

    def test_array_stack_iteration(self):
        """Test __iter__ for ArrayStack, yielding elements from top to bottom."""
        stack = ArrayStack(size=3)
        stack.push(1)
        stack.push(2)
        
        # Iteration

# --- New tests from Iteration 2 ---
from abc import ABCMeta, abstractmethod
import pytest
from unittest.mock import patch
from source_module import AbstractStack, ArrayStack, LinkedListStack, StackNode

# --- Tests for AbstractStack (Focusing on behavior checks where possible) ---

def test_abstract_stack_initialization():
    """Test that AbstractStack initializes correctly with _top = -1."""
    stack = AbstractStack()
    assert stack._top == -1
    assert stack.is_empty() is True
    assert len(stack) == 0

def test_abstract_stack_is_empty_after_init():
    """Test that an initialized AbstractStack reports itself as empty."""
    stack = AbstractStack()
    assert stack.is_empty() is True

def test_abstract_stack_len_after_init():
    """Test that an initialized AbstractStack has a length of 0."""
    stack = AbstractStack()
    assert len(stack) == 0

# Note: We cannot test push/pop/peek behavior directly on AbstractStack because they are abstract methods.
# We rely on testing concrete implementations (ArrayStack, LinkedListStack).

# --- Tests for ArrayStack ---

@pytest.fixture
def array_stack_default():
    """Fixture for a default ArrayStack (size=10)."""
    return ArrayStack()

@pytest.fixture
def array_stack_small():
    """Fixture for an ArrayStack with a small size for boundary testing."""
    return ArrayStack(size=3)

def test_array_stack_initialization():
    """Test ArrayStack initialization with default size."""
    stack = ArrayStack()
    assert len(stack._array) == 10
    assert stack._top == -1
    assert stack.is_empty() is True

def test_array_stack_initialization_with_size(array_stack_small):
    """Test ArrayStack initialization with a specified size."""
    assert len(array_stack_small._array) == 3
    assert array_stack_small._top == -1
    assert array_stack_small.is_empty() is True

def test_array_stack_push_and_len(array_stack_default):
    """Test pushing elements and checking the length."""
    array_stack_default.push(10)
    assert len(array_stack_default) == 1
    assert array_stack_default._top == 0

    array_stack_default.push(20)
    assert len(array_stack_default) == 2
    assert array_stack_default._top == 1

def test_array_stack_push_to_full_and_expand(array_stack_small):
    """Test pushing elements until the array is full and expansion occurs."""
    # Array size is 3. Indices 0, 1, 2 are valid. _top starts at -1.
    array_stack_small.push(1) # _top = 0
    array_stack_small.push(2) # _top = 1
    array_stack_small.push(3) # _top = 2 (Full)

    # Pushing the 4th element should trigger _expand()
    array_stack_small.push(4) # Should trigger _expand()

    # Check if expansion happened (size should be doubled, 3 -> 6)
    assert len(array_stack_small._array) == 6
    # The new top index should be 3 (since it was 2 before push, and _top increments before assignment)
    # Wait, _top was 2. push increments _top to 3. _array[3] is set.
    assert array_stack_small._top == 3
    assert array_stack_small._array[3] == 4

def test_array_stack_pop_behavior(array_stack_default):
    """Test the pop operation removes the correct top element and updates _top."""
    array_stack_default.push(100)
    array_stack_default.push(200)

    popped_value = array_stack_default.pop()
    assert popped_value == 200
    assert array_stack_default._top == 0
    assert len(array_stack_default) == 1

    popped_value_2 = array_stack_default.pop()
    assert popped_value_2 == 100
    assert array_stack_default._top == -1
    assert array_stack_default.is_empty() is True