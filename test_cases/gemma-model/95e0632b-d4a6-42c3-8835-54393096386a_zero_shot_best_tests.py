import pytest
from source_module import remove_range

# Helper function to create a linked list from a list
def create_linked_list(data):
    if not data:
        return None
    head = type('Node', (object,), {})()  # Dummy head for easier construction if needed, though we use actual nodes
    current = type('Node', (object,), {})()
    current.next = type('Node', (object,), {})()
    head.next = current
    
    node_class = type('Node', (object,), {})
    
    head = node_class()
    current = head
    for val in data:
        new_node = node_class()
        new_node.data = val
        current.next = new_node
        current = new_node
    return head

# Helper function to convert linked list to list for easy assertion
def linked_list_to_list(head):
    result = []
    current = head
    while current:
        result.append(current.data)
        current = current.next
    return result

def test_remove_range_normal_case():
    """Test removing a range in the middle of the list."""
    # List: [8, 13, 17, 4, 9, 12, 98, 41, 7, 23, 0, 92] (Size 12)
    # Indices: 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11
    # remove_range(list, 3, 8) -> removes elements at indices 3, 4, 5, 6, 7, 8
    # Elements to remove: [4, 9, 12, 98, 41, 7]
    # Expected result: [8, 13, 17, 23, 0, 92]
    
    initial_list = [8, 13, 17, 4, 9, 12, 98, 41, 7, 23, 0, 92]
    head = create_linked_list(initial_list)
    
    new_head = remove_range(head, 3, 8)
    
    expected = [8, 13, 17, 23, 0, 92]
    assert linked_list_to_list(new_head) == expected

def test_remove_range_start_at_zero():
    """Test removing a range starting at index 0."""
    # List: [10, 20, 30, 40]
    # remove_range(list, 0, 2) -> removes [10, 20, 30]
    # Expected result: [40]
    
    initial_list = [10, 20, 30, 40]
    head = create_linked_list(initial_list)
    
    new_head = remove_range(head, 0, 2)
    
    expected = [40]
    assert linked_list_to_list(new_head) == expected

def test_remove_range_end_at_last_element():
    """Test removing a range ending at the last element."""
    # List: [1, 2, 3, 4, 5] (Size 5)
    # remove_range(list, 2, 4) -> removes elements at indices 2, 3, 4 ([3, 4, 5])
    # Expected result: [1, 2]
    
    initial_list = [1, 2, 3, 4, 5]
    head = create_linked_list(initial_list)
    
    new_head = remove_range(head, 2, 4)
    
    expected = [1, 2]
    assert linked_list_to_list(new_head) == expected

def test_remove_range_start_and_end_are_same():
    """Test case where start index equals end index (should remove one element)."""
    # List: [10, 20, 30, 40]
    # remove_range(list, 1, 1