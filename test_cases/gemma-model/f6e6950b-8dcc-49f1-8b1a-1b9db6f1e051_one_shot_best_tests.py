import pytest
from source_module import reverse_list, reverse_list_recursive

# Helper class definition for ListNode, as it is implied by the function signatures
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create_linked_list(elements):
    """Helper function to create a linked list from a list of values."""
    if not elements:
        return None
    head = ListNode(elements[0])
    current = head
    for val in elements[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def linked_list_to_list(head):
    """Helper function to convert a linked list to a Python list for easy comparison."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

def test_reverse_list_empty_list():
    """Test reversing an empty linked list."""
    head = None
    reversed_head = reverse_list(head)
    assert reversed_head is None

def test_reverse_list_single_node():
    """Test reversing a linked list with a single node."""
    head = ListNode(1)
    reversed_head = reverse_list(head)
    assert reversed_head.val == 1
    assert reversed_head.next is None

def test_reverse_list_two_nodes():
    """Test reversing a linked list with two nodes."""
    # List: 1 -> 2
    head = create_linked_list([1, 2])
    reversed_head = reverse_list(head)
    # Expected: 2 -> 1
    assert reversed_head.val == 2
    assert reversed_head.next.val == 1
    assert reversed_head.next.next is None

def test_reverse_list_three_nodes():
    """Test reversing a linked list with three nodes."""
    # List: 1 -> 2 -> 3
    head = create_linked_list([1, 2, 3])
    reversed_head = reverse_list(head)
    # Expected: 3 -> 2 -> 1
    assert reversed_head.val == 3
    assert reversed_head.next.val == 2
    assert reversed_head.next.next.val == 1
    assert reversed_head.next.next.next is None

def test_reverse_list_longer_list():
    """Test reversing a longer linked list."""
    # List: 1 -> 2 -> 3 -> 4 -> 5
    elements = [1, 2, 3, 4, 5]
    head = create_linked_list(elements)
    reversed_head = reverse_list(head)
    # Expected: 5 -> 4 -> 3 -> 2 -> 1
    result_list = linked_list_to_list(reversed_head)
    assert result_list == [5, 4, 3, 2, 1]

def test_reverse_list_with_null_next_at_start():
    """Test case where the list structure is simple (e.g., only head)."""
    head = ListNode(10)
    reversed_head = reverse_list(head)
    assert reversed_head.val == 10
    assert reversed_head.next is None

def test_reverse_list_with_cycle_is_not_handled():
    """
    Test behavior with a list that might imply a cycle if not handled, 
    though the iterative solution should terminate if the input is a standard list.
    We test a simple linear list structure.
    """
    # List: 1 -> 2
    head = create_linked_list([1, 2])
    reversed_head = reverse_list(head)
    result_list = linked_list_to_list(reversed_head)
    assert result_list == [2, 1]


def test_reverse_list_recursive_empty_list():
    """Test recursively reversing an empty linked list."""
    head = None
    reversed_head = reverse_list_recursive(head)
    assert reversed_head is None

def test_reverse_list_recursive_single_node():
    """Test recursively reversing a linked list with a single node."""
    head = ListNode(5)
    reversed_head = reverse