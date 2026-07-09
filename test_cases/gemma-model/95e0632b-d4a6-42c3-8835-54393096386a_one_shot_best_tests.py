import pytest
from source_module import remove_range

# Helper function to create a linked list from a Python list
def create_linked_list(data):
    if not data:
        return None
    head = None
    current = None
    for item in data:
        new_node = type('Node', (object,), {'data': item, 'next': None})()
        if head is None:
            head = new_node
            current = head
        else:
            current.next = new_node
            current = new_node
    return head

# Helper function to convert a linked list back to a Python list for easy assertion
def linked_list_to_list(head):
    result = []
    current = head
    while current:
        result.append(current.data)
        current = current.next
    return result

def test_remove_range_normal_case():
    """Tests the removal of a middle range of elements."""
    # List: [8, 13, 17, 4, 9, 12, 98, 41, 7, 23, 0, 92] (Size 12)
    # Indices: 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11
    head = create_linked_list([8, 13, 17, 4, 9, 12, 98, 41, 7, 23, 0, 92])
    
    # remove_range(list, 3, 8) removes elements at indices 3, 4, 5, 6, 7, 8
    # Elements removed: [4, 9, 12, 98, 41, 7]
    # Expected List: [8, 13, 17, 23, 0, 92]
    new_head = remove_range(head, 3, 8)
    
    expected = [8, 13, 17, 23, 0, 92]
    assert linked_list_to_list(new_head) == expected

def test_remove_range_start_at_zero():
    """Tests the case where the removal starts at index 0."""
    # List: [10, 20, 30, 40]
    head = create_linked_list([10, 20, 30, 40])
    
    # remove_range(list, 0, 1) removes elements at indices 0, 1 ([10, 20])
    # Expected List: [30, 40]
    new_head = remove_range(head, 0, 1)
    
    expected = [30, 40]
    assert linked_list_to_list(new_head) == expected

def test_remove_range_end_at_last_element():
    """Tests the case where the removal ends at the last element."""
    # List: [1, 2, 3, 4, 5]
    head = create_linked_list([1, 2, 3, 4, 5])
    
    # remove_range(list, 2, 4) removes elements at indices 2, 3, 4 ([3, 4, 5])
    # Expected List: [1, 2]
    new_head = remove_range(head, 2, 4)
    
    expected = [1, 2]
    assert linked_list_to_list(new_head) == expected

def test_remove_range_start_equals_end():
    """Tests the case where start index equals end index (removes a single element)."""
    # List: [10, 20, 30, 40]
    head = create_linked_list([10, 20, 30, 40])
    
    # remove_range(list, 1, 1) removes element at index 1 (20)
    # Expected List: [10, 30, 40]
    new_head = remove_range(head, 1, 1)