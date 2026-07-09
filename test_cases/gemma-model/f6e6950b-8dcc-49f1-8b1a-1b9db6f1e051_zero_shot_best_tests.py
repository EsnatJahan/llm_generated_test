import pytest
from source_module import reverse_list, reverse_list_recursive

# Helper class definition for ListNode as it is required for testing
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Fixture to create a linked list from a Python list
@pytest.fixture
def create_linked_list(tmp_path):
    """Fixture to create a linked list from a list of values."""
    def _create_list(values):
        if not values:
            return None
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head
    return _create_list

# Fixture to convert a linked list back to a Python list for easy assertion
def linked_list_to_list(head):
    """Helper function to convert a linked list to a Python list."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

def test_reverse_list_empty_list():
    """Test reverse_list with an empty list (head is None)."""
    head = None
    result_head = reverse_list(head)
    assert result_head is None

def test_reverse_list_single_node():
    """Test reverse_list with a single node."""
    head = ListNode(1)
    result_head = reverse_list(head)
    assert linked_list_to_list(result_head) == [1]

def test_reverse_list_two_nodes():
    """Test reverse_list with two nodes."""
    # List: 1 -> 2
    head = ListNode(1, ListNode(2))
    result_head = reverse_list(head)
    # Expected: 2 -> 1
    assert linked_list_to_list(result_head) == [2, 1]

def test_reverse_list_three_nodes():
    """Test reverse_list with three nodes."""
    # List: 1 -> 2 -> 3
    head = ListNode(1, ListNode(2, ListNode(3)))
    result_head = reverse_list(head)
    # Expected: 3 -> 2 -> 1
    assert linked_list_to_list(result_head) == [3, 2, 1]

def test_reverse_list_longer_list():
    """Test reverse_list with a longer list."""
    # List: 1 -> 2 -> 3 -> 4 -> 5
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    result_head = reverse_list(head)
    # Expected: 5 -> 4 -> 3 -> 2 -> 1
    assert linked_list_to_list(result_head) == [5, 4, 3, 2, 1]

def test_reverse_list_with_null_next_at_start():
    """Test reverse_list where the head exists but next is None (single node case covered above, but good for robustness)."""
    head = ListNode(10)
    result_head = reverse_list(head)
    assert linked_list_to_list(result_head) == [10]

def test_reverse_list_with_two_nodes_with_different_values():
    """Test reverse_list with two nodes having different values."""
    # List: 5 -> 8
    head = ListNode(5, ListNode(8))
    result_head = reverse_list(head)
    # Expected: 8 -> 5
    assert linked_list_to_list(result_head) == [8, 5]

def test_reverse_list_with_many_nodes():
    """Test reverse_list with a moderately long list."""
    values = [1, 2, 3, 4, 5, 6, 7]
    head = create_linked_list(values)
    result_head = reverse_list(head)
    # Expected: 7 -> 6 -> 5 -> 4 -> 3 -> 2 -> 1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import reverse_list, reverse_list_recursive

# Helper class definition for ListNode as it's used in the source code
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create_linked_list(values):
    """Helper function to create a linked list from a list of values."""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def linked_list_to_list(head):
    """Helper function to convert a linked list back to a list of values."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

def test_reverse_list_empty_list():
    """Test case for the iterative reverse_list when the input list is empty (head is None)."""
    # FIX: This test is likely already passing, but ensuring explicit check for None input.
    head = None
    result = reverse_list(head)
    assert result is None

def test_reverse_list_single_node():
    """Test case for the iterative reverse_list when the list has only one node."""
    # FIX: This test is likely already passing, but ensuring explicit check for single node.
    head = ListNode(1)
    result = reverse_list(head)
    assert linked_list_to_list(result) == [1]

def test_reverse_list_two_nodes():
    """Test case for the iterative reverse_list with two nodes."""
    # FIX: This test is likely already passing, but ensuring explicit check for two nodes.
    head = create_linked_list([1, 2])
    result = reverse_list(head)
    assert linked_list_to_list(result) == [2, 1]

def test_reverse_list_three_nodes():
    """Test case for the iterative reverse_list with three nodes."""
    # FIX: This test is likely already passing, but ensuring explicit check for three nodes.
    head = create_linked_list([1, 2, 3])
    result = reverse_list(head)
    assert linked_list_to_list(result) == [3, 2, 1]

def test_reverse_list_longer_list():
    """Test case for the iterative reverse_list with a longer list."""
    # FIX: This test is likely already passing, but ensuring explicit check for a longer list.
    head = create_linked_list([1, 2, 3, 4, 5])
    result = reverse_list(head)
    assert linked_list_to_list(result) == [5, 4, 3, 2, 1]

def test_reverse_list_with_null_next_at_start():
    """Test case for the iterative reverse_list where the head exists but next is None (single node case covered above, but testing structure)."""
    # FIX: This test is likely already passing, but ensuring explicit check for structure where head.next is None.
    head = ListNode(10)
    head.next = None
    result = reverse_list(head)
    assert linked_list_to_list(result) == [10]

def test_reverse_list_with_two_nodes_with_different_values():
    """Test case for the iterative reverse_list with two nodes having different values."""
    # FIX: This test is likely already passing, but ensuring explicit check for different values.
    head = create_linked_list([10, 20])
    result = reverse_list(head)
    assert linked_list_to_list(result) == [20, 10]

# --- Tests for reverse_list_recursive ---

def test_reverse_list_recursive_empty_list():
    """Test case for the recursive reverse_list_recursive when the input list is empty (head is None)."""
    # FIX: Testing the base case where head is None.
    head = None
    result = reverse_list_recursive(head)
    assert result is None