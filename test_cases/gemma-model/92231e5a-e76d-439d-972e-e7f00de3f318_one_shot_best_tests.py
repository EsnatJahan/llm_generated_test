import pytest
from source_module import DoublyLinkedListNode, SinglyLinkedListNode

def test_doubly_linked_list_node_initialization():
    """Test initialization of DoublyLinkedListNode."""
    node = DoublyLinkedListNode(10)
    assert node.value == 10
    assert node.next is None
    assert node.prev is None

def test_singly_linked_list_node_initialization():
    """Test initialization of SinglyLinkedListNode."""
    node = SinglyLinkedListNode(20)
    assert node.value == 20
    assert node.next is None

def test_doubly_linked_list_node_initialization_with_value_zero():
    """Test initialization of DoublyLinkedListNode with a zero value."""
    node = DoublyLinkedListNode(0)
    assert node.value == 0
    assert node.next is None
    assert node.prev is None

def test_singly_linked_list_node_initialization_with_negative_value():
    """Test initialization of SinglyLinkedListNode with a negative value."""
    node = SinglyLinkedListNode(-5)
    assert node.value == -5
    assert node.next is None