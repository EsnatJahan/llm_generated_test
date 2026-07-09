from __future__ import annotations
from dataclasses import dataclass
import pytest
from source_module import Node, print_linked_list, insert_node, rotate_to_the_right

def test_print_linked_list_empty_list():
    """Test print_linked_list when the head is None (empty list)."""
    head = None
    # print_linked_list should not raise an error and should not print anything
    # We check that no output is produced by checking the return type (None) and ensuring no exception is raised.
    try:
        print_linked_list(head)
    except Exception as e:
        pytest.fail(f"print_linked_list raised an exception on empty list: {e}")

def test_print_linked_list_single_node():
    """Test print_linked_list for a list with a single node."""
    head = Node(data=42)
    # Since print_linked_list uses print(), we capture stdout to verify the output format.
    with pytest.capsys() as capsys:
        print_linked_list(head)
        captured = capsys.readouterr()
        # The function prints the data of the last node after the loop finishes.
        assert captured.out == "42"

def test_print_linked_list_multiple_nodes():
    """Test print_linked_list for a list with multiple nodes, based on doctest."""
    # Setup: 0 -> 2 -> 1 -> 4 -> 5
    head = insert_node(None, 0)
    head = insert_node(head, 2)
    head = insert_node(head, 1)
    head = insert_node(head, 4)
    head = insert_node(head, 5)

    with pytest.capsys() as capsys:
        print_linked_list(head)
        captured = capsys.readouterr()
        assert captured.out == "0->2->1->4->5"

def test_insert_node_empty_list():
    """Test insert_node when the initial head is None."""
    # Expected: returns the new node as the head
    new_head = insert_node(None, 10)
    assert isinstance(new_head, Node)
    assert new_head.data == 10
    assert new_head.next_node is None

def test_insert_node_append_to_existing_list():
    """Test insert_node when appending to an existing list."""
    # Setup: 10 -> 9 -> 8
    head = insert_node(None, 10)
    head = insert_node(head, 9)
    head = insert_node(head, 8)

    # Expected: 10 -> 9 -> 8
    new_head = insert_node(head, 7)

    # Check structure and head reference
    assert new_head is head  # Head should remain the same
    assert new_head.data == 8  # Check if the original head is still the start
    assert new_head.next_node.data == 7  # Check if 7 is appended correctly
    assert new_head.next_node.next_node is None

def test_rotate_to_the_right_empty_list():
    """Test rotate_to_the_right raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="The linked list is empty."):
        rotate_to_the_right(None, places=1)

def test_rotate_to_the_right_single_node():
    """Test rotate_to_the_right for a list with only one element."""
    # Setup: head = Node(1)
    head = insert_node(None, 1)
    # Rotating a single element list should return the same head
    new_head = rotate_to_the_right(head, places=5)
    assert new_head is head
    assert new_head.data == 1
    assert new_head.next_node is None

def test_rotate_to_the_right_no_rotation_needed():
    """Test rotate_to_the_right when places is a multiple of the list length."""
    # Setup: 1 -> 2 -> 3 (Length = 3)
    head = insert_node(None, 1)
    head = insert_node(head, 2)
    head = insert_node(head, 3)