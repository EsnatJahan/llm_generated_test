import pytest
from source_module import Node, DoublyLinkedList

class TestNode:
    """Tests for the Node class."""

    def test_node_initialization(self):
        """Test that a Node is initialized correctly with data and None pointers."""
        node = Node(10)
        assert node.data == 10
        assert node.previous is None
        assert node.next is None
        assert str(node) == '10'

class TestDoublyLinkedListInit:
    """Tests for the DoublyLinkedList initialization."""

    def test_initialization_state(self):
        """Test that a newly created DoublyLinkedList is empty."""
        ll = DoublyLinkedList()
        assert ll.head is None
        assert ll.tail is None
        assert ll.is_empty() is True
        assert len(ll) == 0
        assert str(ll) == ''

class TestDoublyLinkedListIteration:
    """Tests for the __iter__ method."""

    def test_iteration_empty_list(self):
        """Test iteration over an empty list yields nothing."""
        ll = DoublyLinkedList()
        assert list(ll) == []

    def test_iteration_with_elements(self):
        """Test iteration order and content based on doctest."""
        ll = DoublyLinkedList()
        ll.insert_at_head('b')
        ll.insert_at_head('a')
        ll.insert_at_tail('c')
        
        # Expected order based on doctest: ('a', 'b', 'c')
        assert list(ll) == ['a', 'b', 'c']

class TestDoublyLinkedListStringRepresentation:
    """Tests for the __str__ method."""

    def test_string_representation_empty_list(self):
        """Test string representation of an empty list."""
        ll = DoublyLinkedList()
        assert str(ll) == ''

    def test_string_representation_with_elements(self):
        """Test string representation based on doctest."""
        ll = DoublyLinkedList()
        ll.insert_at_tail('a')
        ll.insert_at_tail('b')
        ll.insert_at_tail('c')
        
        # Expected: 'a->b->c'
        assert str(ll) == 'a->b->c'

class TestDoublyLinkedListLength:
    """Tests for the __len__ method."""

    def test_length_of_empty_list(self):
        """Test length of an empty list."""
        ll = DoublyLinkedList()
        assert len(ll) == 0

    def test_length_after_insertions(self):
        """Test length after inserting multiple elements."""
        ll = DoublyLinkedList()
        # Insert 5 elements: 1, 2, 3, 4, 5
        for i in range(0, 5):
            ll.insert_at_nth(i, i + 1)
        
        assert len(ll) == 5

class TestInsertAtHead:
    """Tests for the insert_at_head method."""

    def test_insert_at_head_on_empty_list(self):
        """Test inserting the first element into an empty list."""
        ll = DoublyLinkedList()
        ll.insert_at_head('first')
        
        assert len(ll) == 1
        assert ll.head.data == 'first'
        assert ll.tail.data == 'first'
        assert ll.head.previous is None
        assert ll.tail.next is None
        assert list(ll) == ['first']

    def test_insert_at_head_at_index_zero(self):
        """Test inserting at index 0 (should behave like insert_at_head)."""
        ll = DoublyLinkedList()
        ll.insert_at_nth(0, 10)
        
        assert len(ll) == 1
        assert ll.head.data == 10
        assert ll.tail.data == 10

    def test_insert_at_head_at_index_greater_than_zero(self):
        """Test inserting at an index > 0 (should behave like insert_at_nth)."""
        ll = DoublyLinkedList()
        ll.insert_at_nth(0, 1) # List: [1]
        ll.insert_at_nth(1, 2) # List: [2

# --- New tests from Iteration 2 ---
from unittest.mock import patch
import pytest
from unittest.mock import MagicMock, patch
from source_module import DoublyLinkedList, Node

def test_insert_at_nth_empty_list_head():
    """
    FIX: Test inserting at index 0 into an empty list, which should initialize head and tail.
    This covers the initialization branch in insert_at_nth.
    """
    linked_list = DoublyLinkedList()
    linked_list.insert_at_nth(0, 10)
    assert linked_list.head is not None
    assert linked_list.tail is not None
    assert linked_list.head.data == 10
    assert linked_list.tail.data == 10
    assert len(linked_list) == 1
    assert str(linked_list) == '10'

def test_insert_at_nth_empty_list_tail():
    """
    FIX: Test inserting at index 0 (which should behave like head insertion) into an empty list.
    This verifies the initialization branch for index 0.
    """
    linked_list = DoublyLinkedList()
    linked_list.insert_at_nth(0, 20)
    assert linked_list.head is not None
    assert linked_list.tail is not None
    assert linked_list.head.data == 20
    assert linked_list.tail.data == 20
    assert len(linked_list) == 1
    assert str(linked_list) == '20'

def test_insert_at_nth_valid_middle():
    """
    Test inserting into the middle of a non-empty list.
    This covers the 'else' branch of insert_at_nth where index is between 0 and length.
    """
    linked_list = DoublyLinkedList()
    linked_list.insert_at_nth(0, 1)
    linked_list.insert_at_nth(2, 3)  # List is now [1, None, 3] conceptually, actual: 1 <-> 3
    # Based on doctest logic: insert_at_nth(0, 1) -> [1]
    # Then insert_at_nth(2, 3) -> [1, X, 3] (where X is the node inserted at index 1)
    # Let's trace based on doctest:
    # linked_list = DoublyLinkedList()
    # linked_list.insert_at_nth(0, 1) -> List: [1] (head=1, tail=1)
    # linked_list.insert_at_nth(2, 3) -> length=1. index=2. Should raise IndexError based on current implementation logic (0 <= index <= length).
    # Re-reading doctest: linked_list.insert_at_nth(2, 4) -> linked_list.insert_at_nth(2, 3) -> str(linked_list) -> '1->2->3->4'
    # This implies the list state before the final insert was [1, 2, 3, 4] (length 4, indices 0..3).
    
    # Let's follow the doctest sequence precisely:
    linked_list_doc = DoublyLinkedList()
    linked_list_doc.insert_at_nth(0, 2)  # List: [2]
    linked_list_doc.insert_at_nth(0, 1)  # List: [1, 2] (1 inserted at head)
    linked_list_doc.insert_at_nth(2, 4)  # List: [1, 2, 4] (4 inserted at tail, index=2, length=2. index == length)
    linked_list_doc.insert_at_nth(2, 3)  # List: [1, 2, 3, 4] (3 inserted at index 2, length=3. index == length)
    
    assert len(linked_list_doc) == 4
    assert str(linked_list_doc) == '1->2->3->4'
    assert list(linked_list_doc) == ['1', '2', '3', '4']