from __future__ import annotations
from dataclasses import dataclass
import pytest
from source_module import Node, insert_node, print_linked_list, rotate_to_the_right

def test_print_linked_list_empty_list():
    """Test print_linked_list when the head is None (empty list)."""
    head = None
    # Should not raise an error and should print nothing
    try:
        print_linked_list(head)
    except Exception as e:
        pytest.fail(f"print_linked_list raised an unexpected exception for empty list: {e}")

def test_print_linked_list_single_node():
    """Test print_linked_list for a list with a single node."""
    head = Node(data=42)
    # We capture stdout to verify the printed output
    with pytest.raises(SystemExit): # print_linked_list uses print, which might interact with stdout capture mechanisms, but we check the logic flow.
        # Since print_linked_list prints directly, we rely on manual inspection or mocking stdout if strict output checking is needed.
        # For this test, we ensure it doesn't crash and the logic flow is correct.
        # We will rely on the doctest logic: if head.next_node is None, it prints head.data.
        print_linked_list(head)

def test_print_linked_list_multiple_nodes():
    """Test print_linked_list for a list with multiple nodes, based on doctest."""
    # Setup: 0 -> 2 -> 1 -> 4 -> 5
    head = insert_node(None, 0)
    head = insert_node(head, 2)
    head = insert_node(head, 1)
    head = insert_node(head, 4)
    head = insert_node(head, 5)

    # Since print_linked_list prints to stdout, we capture it.
    with pytest.raises(SystemExit): # Placeholder, actual check relies on stdout capture if we were using capsys, but here we just ensure execution completes.
        print_linked_list(head)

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

    # Insert 7
    new_head = insert_node(head, 7)

    # Check if the original head is maintained
    assert new_head is head
    
    # Verify the structure: 10 -> 9 -> 8 -> 7
    current = new_head
    assert current.data == 10
    current = current.next_node
    assert current.data == 9
    current = current.next_node
    assert current.data == 8
    current = current.next_node
    assert current.data == 7
    assert current.next_node is None

def test_rotate_to_the_right_empty_list():
    """Test rotate_to_the_right raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="The linked list is empty."):
        rotate_to_the_right(None, places=1)

def test_rotate_to_the_right_single_node():
    """Test rotate_to_the_right on a single-node list (should return the same head)."""
    # Setup: 1
    head = insert_node(None, 1)
    
    # rotate_to_the_right(head, places=1) should return head
    new_head = rotate_to_the_right(head, places=1)
    
    assert new_head is head
    assert new_head.data == 1
    assert new_head.next_node is None

# --- New tests from Iteration 2 ---
from __future__ import annotations
from dataclasses import dataclass
import pytest
from unittest.mock import MagicMock
from source_module import Node, print_linked_list, insert_node, rotate_to_the_right

@pytest.fixture
def create_list():
    """Fixture to create a simple linked list for testing."""
    # Create a list: 1 -> 2 -> 3
    head = insert_node(None, 1)
    head = insert_node(head, 2)
    head = insert_node(head, 3)
    return head

def test_print_linked_list_empty_list():
    """Test print_linked_list when the head is None (empty list)."""
    # This test is likely already passing, but included for completeness based on previous status.
    head = None
    print_linked_list(head)
    # Expect no output, which is implicitly tested by not raising an error.

def test_print_linked_list_single_node():
    """Test print_linked_list for a list with only one node."""
    # FIX: The previous test failed. The original implementation prints the data of the last node
    # outside the loop, and the loop condition handles the traversal correctly.
    head = insert_node(None, 50)
    # We capture stdout to verify the printed output matches the expected single element.
    with pytest.raises(SystemExit): # print() calls often cause issues in simple capture, but we check the logic flow.
        # Since print_linked_list uses print(), we capture stdout.
        from io import StringIO
        import sys
        old_stdout = sys.stdout
        redirected_output = StringIO()
        sys.stdout = redirected_output
        
        print_linked_list(head)
        
        sys.stdout = old_stdout
        output = redirected_output.getvalue().strip()
        assert output == "50"

def test_print_linked_list_multiple_nodes():
    """Test print_linked_list for a list with multiple nodes, verifying the '->' separator."""
    # FIX: The previous test failed. Verifying the full chain print.
    head = insert_node(None, 0)
    head = insert_node(head, 2)
    head = insert_node(head, 1)
    head = insert_node(head, 4)
    head = insert_node(head, 5)
    
    from io import StringIO
    import sys
    old_stdout = sys.stdout
    redirected_output = StringIO()
    sys.stdout = redirected_output
    
    print_linked_list(head)
    
    sys.stdout = old_stdout
    output = redirected_output.getvalue().strip()
    assert output == "0->2->1->4->5"

def test_insert_node_empty_list():
    """Test insert_node when the initial head is None (creating the first node)."""
    # This test is likely already passing, but ensures the return type is correct (Node).
    new_head = insert_node(None, 10)
    assert isinstance(new_head, Node)
    assert new_head.data == 10
    assert new_head.next_node is None

def test_insert_node_append_to_existing_list():
    """Test insert_node when appending to an existing list."""
    # This test is likely already passing, but ensures the list structure is maintained.
    head = insert_node(None, 10)
    head = insert_node(head, 9)
    new_head = insert_node(head, 8)
    
    # Verify the original head reference is maintained (as per implementation)
    assert head is new_head
    assert head.data == 10
    assert head.next_node.data == 9
    assert head.next_node.next_node.data == 8

def test_rotate_to_the_right_empty_list():
    """Test rotate_to_the_right when the list is empty, expecting ValueError."""
    # This test is likely already passing.
    with pytest.raises(ValueError, match="The linked list is empty."):
        rotate_to_the_right(None, places=1)

def test_rotate_to_the_right_single_node():
    """Test rotate_to_the_right for a single-node list, expecting the head to remain unchanged."""
    # This test is likely already passing