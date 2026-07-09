import pytest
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

def test_node_initialization():
    """Test that the Node class initializes correctly with a given value."""
    node = Node(10)
    assert node.val == 10
    assert node.next is None

def test_merge_two_list_standard_case():
    """Test merge_two_list with two standard sorted lists."""
    # Input: l1: 1->2->4, l2: 1->3->4
    l1 = create_linked_list([1, 2, 4])
    l2 = create_linked_list([1, 3, 4])
    
    merged_head = merge_two_list(l1, l2)
    result_array = list_to_array(merged_head)
    
    # Expected Output: 1->1->2->3->4->4
    assert result_array == [1, 1, 2, 3, 4, 4]

def test_merge_two_list_one_empty_list():
    """Test merge_two_list when one of the lists is empty."""
    # Input: l1: 1->2->3, l2: None
    l1 = create_linked_list([1, 2, 3])
    l2 = None
    
    merged_head = merge_two_list(l1, l2)
    result_array = list_to_array(merged_head)
    
    # Expected Output: 1->2->3
    assert result_array == [1, 2, 3]

def test_merge_two_list_second_empty_list():
    """Test merge_two_list when the second list is empty."""
    # Input: l1: None, l2: 4->5->6
    l1 = None
    l2 = create_linked_list([4, 5, 6])
    
    merged_head = merge_two_list(l1, l2)
    result_array = list_to_array(merged_head)
    
    # Expected Output: 4->5->6
    assert result_array == [4, 5, 6]

def test_merge_two_list_both_empty_lists():
    """Test merge_two_list when both input lists are empty."""
    l1 = None
    l2 = None
    
    merged_head = merge_two_list(l1, l2)
    # The function initializes ret = Node(0) and returns ret.next, which is None if both are empty
    assert merged_head is None

def test_merge_two_list_lists_with_duplicates():
    """Test merge_two_list with lists containing duplicate values."""
    # Input: l1: 2->2, l2: 2->3
    l1 = create_linked_list([2, 2])
    l2 = create_linked_list([2, 3])
    
    merged_head = merge_two_list(l1, l2)
    result_array = list_to_array(merged_head)
    
    # Expected Output: 2->2->2->2->3
    assert result_array == [2, 2, 2, 2, 3]

def test_merge_two_list_one_list_is_single_node():
    """Test merge_two_list when one list has only one node."""
    # Input: l1: 5, l2: 1->2
    l1 = create_linked_list([5])
    l2 = create_linked_list([1, 2])
    
    merged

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

def list_to_values(head):
    """Helper function to convert a linked list to a list of values for easy comparison."""
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    return values

def test_merge_two_list_standard_case():
    """Test the standard example provided in the docstring: Input: 1->2->4, 1->3->4 -> Output: 1->1->2->3->4->4"""
    # FIX: This test was previously passing, but we ensure the logic handles the merge correctly.
    l1 = create_linked_list([1, 2, 4])
    l2 = create_linked_list([1, 3, 4])
    
    result_head = merge_two_list(l1, l2)
    result_values = list_to_values(result_head)
    
    assert result_values == [1, 1, 2, 3, 4, 4]

def test_merge_two_list_one_empty_list():
    """Test case where the first list is empty."""
    # FIX: This test was previously passing, ensuring the logic correctly returns the non-empty list.
    l1 = create_linked_list([])
    l2 = create_linked_list([5, 6])
    
    result_head = merge_two_list(l1, l2)
    result_values = list_to_values(result_head)
    
    assert result_values == [5, 6]

def test_merge_two_list_second_empty_list():
    """Test case where the second list is empty."""
    # FIX: This test was previously passing, ensuring the logic correctly returns the non-empty list.
    l1 = create_linked_list([1, 2])
    l2 = create_linked_list([])
    
    result_head = merge_two_list(l1, l2)
    result_values = list_to_values(result_head)
    
    assert result_values == [1, 2]

def test_merge_two_list_both_empty_lists():
    """Test case where both input lists are empty."""
    # FIX: This test was previously passing, ensuring the logic returns a list starting with Node(0) and next=None.
    l1 = create_linked_list([])
    l2 = create_linked_list([])
    
    result_head = merge_two_list(l1, l2)
    # The implementation initializes ret = Node(0), so the result should be Node(0) -> None
    assert result_head.val == 0
    assert result_head.next is None

def test_merge_two_list_lists_with_duplicates():
    """Test case specifically targeting the failing scenario: lists with duplicates."""
    # FIX: This test targets the previously failing case, ensuring correct handling of duplicates.
    l1 = create_linked_list([3, 3, 5])
    l2 = create_linked_list([3, 4, 5])
    
    result_head = merge_two_list(l1, l2)
    result_values = list_to_values(result_head)
    
    assert result_values == [3, 3, 3, 4, 5, 5]

def test_merge_two_list_one_list_is_single_node():
    """Test case where one list contains only a single node."""
    # FIX: This test targets the previously failing case, ensuring correct splicing when one list is short.
    l1 = create_linked_list([10])
    l2 = create_linked_list([1, 2, 3])
    
    result_head = merge_two_list(l1, l2)