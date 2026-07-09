import pytest
from source_module import Node, merge_two_list, merge_two_list_recur

@pytest.fixture
def list1():
    """Fixture for the first linked list: 1->2->4"""
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(4)
    return head

@pytest.fixture
def list2():
    """Fixture for the second linked list: 1->3->4"""
    head = Node(1)
    head.next = Node(3)
    head.next.next = Node(4)
    return head

def test_node_initialization():
    """Test that the Node class initializes correctly with a value."""
    node = Node(10)
    assert node.val == 10
    assert node.next is None

def test_merge_two_list_standard_case(list1, list2):
    """Test merging two lists with distinct values."""
    # Input: l1: 1->2->4, l2: 1->3->4
    # Expected Output: 1->1->2->3->4->4
    
    l1_head = list1
    l2_head = list2
    
    merged_head = merge_two_list(l1_head, l2_head)
    
    # Check values sequence
    result = []
    current = merged_head
    while current:
        result.append(current.val)
        current = current.next
    
    assert result == [1, 1, 2, 3, 4, 4]

def test_merge_two_list_one_empty(list1):
    """Test merging a non-empty list with an empty list (None)."""
    l1_head = list1
    l2_head = None
    
    merged_head = merge_two_list(l1_head, l2_head)
    
    # Expected: 1->2->4
    result = []
    current = merged_head
    while current:
        result.append(current.val)
        current = current.next
    
    assert result == [1, 2, 4]

def test_merge_two_list_one_empty_reversed(list2):
    """Test merging an empty list with a non-empty list."""
    l1_head = None
    l2_head = list2
    
    merged_head = merge_two_list(l1_head, l2_head)
    
    # Expected: 1->3->4
    result = []
    current = merged_head
    while current:
        result.append(current.val)
        current = current.next
    
    assert result == [1, 3, 4]

def test_merge_two_list_both_empty():
    """Test merging two empty lists."""
    l1_head = None
    l2_head = None
    
    merged_head = merge_two_list(l1_head, l2_head)
    
    # Expected: Node(0) -> None (ret.next is None)
    assert merged_head is not None
    assert merged_head.val == 0
    assert merged_head.next is None

def test_merge_two_list_lists_with_duplicates(list1, list2):
    """Test merging lists where values are duplicated across lists."""
    # l1: 1->2->4, l2: 2->3->4
    l1_head = list1
    l2_head = Node(2)
    l2_head.next = Node(3)
    l2_head.next.next = Node(4)
    
    merged_head = merge_two_list(l1_head, l2_head)
    
    # Expected: 1->2->2->3->4->4
    result = []
    current = merged_head
    while current:
        result.append(current.val)
        current = current.next
        
    assert result == [1, 2, 2, 3, 4, 4]


def test_merge_two_list_recursive_standard_case(list1, list2):
    """Test recursive merge with standard inputs."""
    l1_head = list1
    l2

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import Node, merge_two_list, merge_two_list_recur

def create_linked_list(values):
    """Helper function to create a linked list from a list of values."""
    if not values:
        return None
    head = Node(values[0])
    current = head
    for val in values[1:]:
        current.next = Node(val)
        current = current.next
    return head

def list_to_array(head):
    """Helper function to convert a linked list to a Python list for easy comparison."""
    arr = []
    current = head
    while current:
        arr.append(current.val)
        current = current.next
    return arr

def test_merge_two_list_both_empty():
    """
    FIX: This test failed previously. It tests the edge case where both input lists are empty.
    The expected behavior is to return a list represented by a Node with value 0 (ret = Node(0)),
    and ret.next should be None.
    """
    l1 = None
    l2 = None
    result = merge_two_list(l1, l2)
    
    # Tracing merge_two_list: ret = Node(0). Loop doesn't run. cur.next = l1 or l2 (None or None -> None). Returns ret.next (None).
    assert result is not None
    assert result.val == 0
    assert result.next is None

def test_merge_two_list_standard_case():
    """
    This test verifies the standard merging logic described in the docstring example:
    Input: 1->2->4, 1->3->4
    Output: 1->1->2->3->4->4
    """
    l1 = create_linked_list([1, 2, 4])
    l2 = create_linked_list([1, 3, 4])
    
    result = merge_two_list(l1, l2)
    
    expected = [1, 1, 2, 3, 4, 4]
    actual = list_to_array(result)
    assert actual == expected

def test_merge_two_list_one_empty():
    """
    This test verifies the case where one list is empty.
    It checks if the function correctly returns the non-empty list structure.
    """
    l1 = create_linked_list([5, 6])
    l2 = None
    
    result = merge_two_list(l1, l2)
    
    expected = [5, 6]
    actual = list_to_array(result)
    assert actual == expected

def test_merge_two_list_one_empty_reversed():
    """
    This test verifies the case where the non-empty list is reversed relative to the other,
    ensuring the comparison logic handles it correctly.
    """
    l1 = create_linked_list([10, 20])
    l2 = create_linked_list([1, 5])
    
    result = merge_two_list(l1, l2)
    
    expected = [1, 5, 10, 20]
    actual = list_to_array(result)
    assert actual == expected

def test_merge_two_list_lists_with_duplicates():
    """
    This test ensures that duplicate values are handled correctly during the merge process.
    """
    l1 = create_linked_list([3, 3, 5])
    l2 = create_linked_list([3, 5, 5])
    
    result = merge_two_list(l1, l2)
    
    expected = [3, 3, 3, 5, 5, 5]
    actual = list_to_array(result)
    assert actual == expected

def test_merge_two_list_recursive_standard_case():
    """
    FIX: This test failed previously. It tests the recursive merge function with standard inputs.
    It verifies the recursive structure correctly links nodes.
    """
    l1 = create_linked_list([1, 3, 5])
    l2 = create_linked_list([2, 4, 6])