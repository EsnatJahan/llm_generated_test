import pytest
from source_module import Node, DoublyLinkedList

def test_doubly_linked_list_initialization():
    """Test the initialization of DoublyLinkedList sets head and tail to None."""
    ll = DoublyLinkedList()
    assert ll.head is None
    assert ll.tail is None
    assert ll.is_empty() is True

def test_node_initialization():
    """Test the initialization of a Node."""
    node = Node(10)
    assert node.data == 10
    assert node.previous is None
    assert node.next is None

def test_doubly_linked_list_is_empty_initial():
    """Test that a newly created list is empty."""
    ll = DoublyLinkedList()
    assert ll.is_empty() is True

def test_insert_at_head_initial():
    """Test inserting the first element at the head."""
    ll = DoublyLinkedList()
    ll.insert_at_head('b')
    assert ll.head is Node('b')
    assert ll.tail is Node('b')
    assert ll.head.previous is None
    assert ll.head.next is None
    assert str(ll) == 'b'
    assert len(ll) == 1
    assert ll.is_empty() is False

def test_insert_at_head_multiple():
    """Test inserting multiple elements at the head."""
    ll = DoublyLinkedList()
    ll.insert_at_head('b')
    ll.insert_at_head('a')
    # Expected order: a -> b
    assert ll.head.data == 'a'
    assert ll.head.next.data == 'b'
    assert ll.head.previous is None
    assert ll.head.next.previous.data == 'a'
    assert str(ll) == 'a->b'
    assert len(ll) == 2

def test_insert_at_tail_initial():
    """Test inserting the first element at the tail."""
    ll = DoublyLinkedList()
    ll.insert_at_tail('a')
    assert ll.head is Node('a')
    assert ll.tail is Node('a')
    assert ll.head.previous is None
    assert ll.head.next is None
    assert str(ll) == 'a'
    assert len(ll) == 1

def test_insert_at_tail_multiple():
    """Test inserting multiple elements at the tail."""
    ll = DoublyLinkedList()
    ll.insert_at_tail('a')
    ll.insert_at_tail('b')
    ll.insert_at_tail('c')
    # Expected order: a -> b -> c
    assert ll.head.data == 'a'
    assert ll.tail.data == 'c'
    assert ll.head.next.data == 'b'
    assert ll.tail.previous.data == 'b'
    assert str(ll) == 'a->b->c'
    assert len(ll) == 3

def test_insert_at_nth_at_head_zero():
    """Test inserting at index 0 (head) when list is empty."""
    ll = DoublyLinkedList()
    ll.insert_at_nth(0, 2)
    assert ll.head is Node(2)
    assert ll.tail is Node(2)
    assert ll.head.previous is None
    assert ll.head.next is None
    assert str(ll) == '2'
    assert len(ll) == 1

def test_insert_at_nth_at_head_overwrite():
    """Test inserting at index 0 when list is not empty (should update head)."""
    ll = DoublyLinkedList()
    ll.insert_at_tail('a')
    ll.insert_at_tail('b') # List is 'a->b'
    ll.insert_at_nth(0, 1) # Insert 1 at index 0
    # Expected order: 1 -> a -> b
    assert ll.head.data == 1
    assert ll.head.next.data == 'a'
    assert ll.head.next.previous.data == 1
    assert ll.tail.data == 'b'
    assert str(ll) == '1->a->b'
    assert len(ll) == 3

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import DoublyLinkedList, Node

def test_insert_at_nth_index_out_of_bounds():
    """
    FIX: The doctests show IndexError for negative indices and indices > length.
    This test explicitly checks the boundary conditions defined in insert_at_nth.
    """
    linked_list = DoublyLinkedList()
    
    # Test negative index (should raise IndexError)
    with pytest.raises(IndexError, match='list index out of range'):
        linked_list.insert_at_nth(-1, 666)
        
    # Test index greater than length (should raise IndexError)
    linked_list.insert_at_nth(5, 5) # Length is 0, so index 5 is out of bounds
    with pytest.raises(IndexError, match='list index out of range'):
        linked_list.insert_at_nth(5, 5)

def test_insert_at_nth_at_head_zero():
    """
    Test case derived from doctests: inserting at index 0.
    This covers the branch where self.head is None.
    """
    linked_list = DoublyLinkedList()
    linked_list.insert_at_nth(0, 2)
    assert linked_list.head is not None
    assert linked_list.head.data == 2
    assert linked_list.tail is not None
    assert linked_list.tail.data == 2
    assert linked_list.len() == 1
    assert str(linked_list) == '2'

def test_insert_at_nth_in_middle():
    """
    Test case derived from doctests: inserting into the middle of the list.
    This covers the 'else' block in insert_at_nth.
    """
    linked_list = DoublyLinkedList()
    linked_list.insert_at_nth(0, 1) # List: [1]
    linked_list.insert_at_nth(1, 2) # List: [1, 2]
    linked_list.insert_at_nth(0, 0) # List: [0, 1, 2] (Index 0 insertion)
    
    # Expected state after: insert_at_nth(0, 0) on [1, 2] -> [0, 1, 2]
    assert linked_list.len() == 3
    assert str(linked_list) == '0->1->2'
    
    # Test inserting in the middle (index 1)
    linked_list.insert_at_nth(1, 10) # List: [0, 10, 1, 2]
    assert linked_list.len() == 4
    assert str(linked_list) == '0->10->1->2'

def test_insert_at_nth_at_tail():
    """
    Test case derived from doctests: inserting at the end of the list (index == length).
    This covers the branch where index == length.
    """
    linked_list = DoublyLinkedList()
    linked_list.insert_at_nth(0, 1) # List: [1] (Length 1)
    
    linked_list.insert_at_nth(1, 2) # Insert at index 1 (length)
    assert linked_list.len() == 2
    assert str(linked_list) == '1->2'
    assert linked_list.head.data == 1
    assert linked_list.tail.data == 2
    assert linked_list.head.next.data == 2
    assert linked_list.tail.previous.data == 1

def test_delete_at_nth_head():
    """
    Test case derived from doctests: deleting the head (index 0).
    This covers the specific logic for index == 0 in delete_at_nth.
    """
    linked_list = DoublyLinkedList()
    linked_list.insert_at_nth(0, 1)
    linked_list.insert_at_nth(1, 2)
    linked_list.insert_at_nth(2, 3) # List: [1, 2, 3]
    
    deleted_data = linked_list.delete_at_nth(0)
    assert deleted_data == 1