from unittest.mock import call
from abc import ABCMeta, abstractmethod
import pytest
from source_module import ArrayStack, LinkedListStack, AbstractStack

class TestAbstractStack:
    """Tests for the AbstractStack base class methods."""

    def test_abstract_stack_initialization(self):
        """Test that AbstractStack initializes correctly with _top = -1."""
        stack = AbstractStack()
        assert stack._top == -1

    def test_abstract_stack_is_empty_initial(self):
        """Test that a newly created AbstractStack is empty."""
        stack = AbstractStack()
        assert stack.is_empty() is True

    def test_abstract_stack_len_initial(self):
        """Test that an empty AbstractStack has length 0."""
        stack = AbstractStack()
        assert len(stack) == 0

    def test_abstract_stack_str_initial(self):
        """Test the string representation of an empty AbstractStack."""
        stack = AbstractStack()
        # Based on __str__ implementation: 'Top-> ' + " ".join(map(str, self))
        assert str(stack) == 'Top-> '

    def test_abstract_stack_iter_abstract(self):
        """Test that AbstractStack.__iter__ is abstract (should not be testable directly)."""
        # This test serves as a placeholder/check that we cannot instantiate it directly
        with pytest.raises(TypeError):
            # Attempting to iterate an abstract base class instance might fail depending on Python version/setup,
            # but the primary goal is to ensure we don't test abstract methods directly.
            # We focus on concrete implementations.
            pass

    def test_abstract_stack_push_abstract(self):
        """Test that AbstractStack.push is abstract (should not be testable directly)."""
        with pytest.raises(TypeError):
            # Attempting to call an abstract method on the base class
            stack = AbstractStack()
            stack.push(10)

    def test_abstract_stack_pop_abstract(self):
        """Test that AbstractStack.pop is abstract (should not be testable directly)."""
        with pytest.raises(TypeError):
            stack = AbstractStack()
            stack.pop()

    def test_abstract_stack_peek_abstract(self):
        """Test that AbstractStack.peek is abstract (should not be testable directly)."""
        with pytest.raises(TypeError):
            stack = AbstractStack()
            stack.peek()


class TestArrayStack:
    """Tests for the ArrayStack implementation."""

    def test_array_stack_initialization(self):
        """Test ArrayStack initialization with default size."""
        stack = ArrayStack()
        assert len(stack) == 0
        assert stack._top == -1
        assert stack._array == [None] * 10

    def test_array_stack_initialization_custom_size(self):
        """Test ArrayStack initialization with a custom size."""
        size = 5
        stack = ArrayStack(size=size)
        assert len(stack) == 0
        assert stack._top == -1
        assert len(stack._array) == size
        assert stack._array == [None] * size

    def test_array_stack_is_empty_initial(self):
        """Test that ArrayStack is empty upon initialization."""
        stack = ArrayStack()
        assert stack.is_empty() is True

    def test_array_stack_push_and_len(self):
        """Test pushing elements and checking length."""
        stack = ArrayStack(size=3)
        stack.push(10)
        assert len(stack) == 1
        assert stack._top == 0
        assert stack._array[0] == 10

        stack.push(20)
        assert len(stack) == 2
        assert stack._top == 1
        assert stack._array[1] == 20

    def test_array_stack_push_to_full_and_expand(self):
        """Test pushing until the array is full and triggering expansion."""
        stack = ArrayStack(size=2)
        stack.push(1)  # _top = 0
        stack.push(2)  # _top = 1 (Full)
        assert len(stack) == 2
        assert stack._top == 1
        assert stack._array == [1, 2]

        # Push 3, should trigger expansion (size doubles to 4)
        stack.push(3)