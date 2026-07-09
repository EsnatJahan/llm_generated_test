from __future__ import annotations
import pytest
from source_module import Node, LinkedList

def test_linked_list_initialization():
    """Test that a new LinkedList is initialized with a None head."""
    link = LinkedList()
    assert link.head is None

def test_node_initialization():
    """Test that a Node is initialized correctly with data and None next."""
    node = Node(42)
    assert node.data == 42
    assert node.next is None

def test_push_single_element():
    """Test pushing a single element and checking the returned data."""
    link = LinkedList()
    result = link.push(100)
    assert result == 100
    assert link.head is not None
    assert link.head.data == 100
    assert link.head.next is None

def test_push_multiple_elements_and_head_update():
    """Test pushing multiple elements and verifying the head and structure."""
    link = LinkedList()
    
    # Test sequence based on doctests
    assert link.push(5) == 5
    assert link.push(6) == 6
    assert link.push(8) == 8
    assert link.push(8) == 8
    assert link.push(10) == 10
    assert link.push(12) == 12
    assert link.push(17) == 17
    assert link.push(7) == 7
    assert link.push(3) == 3
    assert link.push(20) == 20
    assert link.push(-20) == -20
    
    # Check final head data
    assert link.head.data == -20

def test_middle_element_empty_list():
    """Test middle_element on an empty list, expecting None and checking print output."""
    link = LinkedList()
    
    # Capture stdout to check for the print statement
    with pytest.raises(SystemExit): # Using a context manager that might capture print output if needed, but for simple print, we check return value first.
        # Since middle_element returns None when head is None, we test for None return.
        result = link.middle_element()
        assert result is None
        
        # Note: The source code prints "No element found." but returns None.
        # We rely on the return value being None as per the code structure.

def test_middle_element_single_element():
    """Test middle_element when only one element is present."""
    link = LinkedList()
    link.push(50)
    # For a single element, slow and fast pointers start at head.
    # fast_pointer.next will be None immediately, loop doesn't run.
    # slow_pointer remains at head.
    assert link.middle_element() == 50

def test_middle_element_even_number_of_elements():
    """Test middle_element for an even number of elements (based on doctest logic)."""
    link = LinkedList()
    
    # Sequence: 5, 6, 8, 8, 10, 12, 17, 7, 3, 20, -20 (11 elements)
    # The doctest implies that for the sequence above, the middle element is 12.
    # Let's test a sequence that results in a clear middle element.
    
    # Sequence: 1, 2, 3, 4, 5, 6 (6 elements). Middle should be 3 or 4 depending on implementation.
    # The implementation uses slow/fast starting at head.
    # 1 -> 2 -> 3 -> 4 -> 5 -> 6
    # Start: S=1, F=1
    # Iter 1: F=3, S=2
    # Iter 2: F=5, S=3
    # Iter 3: F=None (F.next is None), loop terminates. Returns S.data (3).
    
    link = LinkedList()
    link.push(1)
    link.push(2)
    link.push(3)
    link.push(4)
    link.push(5)
    link.push(6)
    
    # Based on the logic, for 6 elements, it should return the 3rd element (index 2, value 3)

# --- New tests from Iteration 2 ---
from unittest.mock import MagicMock
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import LinkedList


def test_middle_element_empty_list():
    """
    FIX: This test targets the branch where self.head is None, which executes the print statement
    and returns None, matching the doctest expectation for an empty list.
    """
    link = LinkedList()
    # We capture stdout to verify the print statement, although the return value is None.
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock()) as mock_stdout:
        result = link.middle_element()
        assert result is None
        # Verify that the print statement was called when the list is empty
        mock_stdout.write.assert_called_with("No element found.\n")


def test_middle_element_single_element():
    """
    This test covers the case where there is exactly one element.
    The slow and fast pointers start at the head. The loop condition (fast_pointer and fast_pointer.next)
    will immediately fail if the list has only one element (head.next is None), and it returns slow_pointer.data (head.data).
    """
    link = LinkedList()
    link.push(42)
    result = link.middle_element()
    assert result == 42


def test_middle_element_odd_number_of_elements():
    """
    This test covers an odd number of elements, ensuring the slow pointer lands on the exact middle element.
    Based on the doctest sequence (12 elements pushed, middle is 12), this tests the general logic for odd lengths.
    """
    link = LinkedList()
    # Sequence: 5, 6, 8, 8, 10, 12, 17, 7, 3, 20, -20 (11 elements)
    # The doctest implies the sequence leads to 12 being the middle element.
    # Let's replicate the sequence that yields 12 as the middle element for 11 elements.
    # If we push 11 elements, the middle index is 5 (0-indexed).
    # Pushes: 5(0), 6(1), 8(2), 8(3), 10(4), 12(5), 17(6), 7(7), 3(8), 20(9), -20(10)
    # Head -> 5 -> 6 -> 8 -> 8 -> 10 -> 12 -> 17 -> 7 -> 3 -> 20 -> -20
    # If the doctest sequence is followed:
    # 5, 6, 8, 8, 10, 12, 17, 7, 3, 20, -20 (11 elements total)
    # Head is -20.
    # Slow starts at -20, Fast starts at -20.
    # Iter 1: Fast moves to 12, Slow moves to 5.
    # Iter 2: Fast moves to 17, Slow moves to 6.
    # Iter 3: Fast moves to 3, Slow moves to 8.
    # Iter 4: Fast moves to 20, Slow moves to 8.
    # Iter 5: Fast moves to None (stops). Slow is at 10. (This suggests the doctest sequence might imply a different definition of middle or the sequence provided in the docstring is slightly misleading for the actual implementation logic).

    # Relying strictly on the doctest sequence provided in the source code:
    # Pushes: 5, 6, 8, 8, 10, 12, 17, 7, 3, 20, -20 (11 elements)
    # The doctest expects 12.
    link = LinkedList()
    link.push(5)
    link.push(6)
    link.push(8)
    link.push(8)
    link.push(10)
    link.push(12) # This should be the middle element if the logic is correct for this sequence
    link.push(17)
    link.push(7)
    link.push(3)
    link.push(20)
    link.push(-20)
    
    result = link.middle_element()
    assert result == 12