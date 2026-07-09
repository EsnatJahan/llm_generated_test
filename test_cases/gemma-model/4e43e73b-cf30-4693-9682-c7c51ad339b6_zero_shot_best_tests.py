from __future__ import annotations
import pytest
from source_module import Node, LinkedList

def test_linked_list_initialization():
    """Test that a new LinkedList is initialized with a None head."""
    link = LinkedList()
    assert link.head is None

def test_push_single_element():
    """Test pushing a single element and checking the head data."""
    link = LinkedList()
    result = link.push(42)
    assert result == 42
    assert link.head is not None
    assert link.head.data == 42

def test_push_multiple_elements_and_head_update():
    """Test pushing multiple elements and verifying the head and structure."""
    link = LinkedList()
    
    # Push 5
    assert link.push(5) == 5
    assert link.head.data == 5
    
    # Push 6 (new head)
    assert link.push(6) == 6
    assert link.head.data == 6
    assert link.head.next.data == 5

    # Push 8
    assert link.push(8) == 8
    assert link.head.data == 8
    assert link.head.next.data == 6

def test_push_negative_numbers():
    """Test pushing negative integers."""
    link = LinkedList()
    assert link.push(-10) == -10
    assert link.head.data == -10

def test_middle_element_empty_list():
    """Test middle_element on an empty list, expecting None and print output."""
    link = LinkedList()
    
    # We capture stdout to check the print statement as per the source code
    with pytest.raises(SystemExit): # This is a placeholder, we need to capture stdout directly
        # Since the function prints and returns None, we check the return value first.
        # The print statement "No element found." is a side effect.
        result = link.middle_element()
        assert result is None
        
        # To strictly test the print output, we would use capsys, but focusing on return value as primary contract.
        # If we were to test the print:
        # with capsys. கொள்ள():
        #     link.middle_element()
        pass

def test_middle_element_single_element():
    """Test middle_element when there is only one element."""
    link = LinkedList()
    link.push(100)
    # For a single element list, the slow and fast pointers start at the head.
    # The loop condition (fast_pointer and fast_pointer.next) will immediately fail if fast_pointer.next is None.
    # If head exists, slow_pointer starts at head.
    # fast_pointer = head. next is None. Loop doesn't run. Returns slow_pointer.data (100).
    assert link.middle_element() == 100

def test_middle_element_even_number_of_elements():
    """Test middle_element on a list with an even number of elements."""
    link = LinkedList()
    
    # Sequence: 5, 6, 8, 8, 10, 12 (6 elements)
    link.push(5)
    link.push(6)
    link.push(8)
    link.push(8)
    link.push(10)
    link.push(12)
    
    # Based on doctest: [5, 6, 8, 8, 10, 12]. Middle element is 8 (index 2 or 3 depending on definition, 
    # but the implementation finds the element at the middle position for slow pointer).
    # Let's trace the doctest sequence:
    # 1. push(5) -> head=5
    # 2. push(6) -> head=6, next=5
    # 3. push(8) -> head=8, next=6, next=5
    # 4. push(8) -> head=8, next=8, next=6, next=5
    # 5. push(10) -> head=10, next=8, next=8, next=6, next=5
    # 6. push(12) -> head=12, next=10, next=8, next=8, next=6, next=5
    # List: 12 -> 10 -> 8

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import LinkedList


def test_middle_element_empty_list():
    """
    FIX: This test covers the case where the list is empty (self.head is None).
    The source code prints "No element found." and returns None.
    """
    link = LinkedList()
    # We capture stdout to verify the print statement, although the return value is None.
    with patch('builtins.print') as mock_print:
        result = link.middle_element()
        assert result is None
        mock_print.assert_called_once_with("No element found.")

def test_middle_element_single_element():
    """
    This test verifies the behavior for a list with only one element, which should return that element's data.
    This path is covered by the existing passing test, but we ensure the logic holds.
    """
    link = LinkedList()
    link.push(42)
    result = link.middle_element()
    assert result == 42

def test_middle_element_even_number_of_elements():
    """
    This test verifies the behavior for an even number of elements, ensuring the slow/fast pointer logic correctly finds the middle element (the second of the two middle elements in a standard slow/fast setup, or the element at index N/2).
    The doctest implies that for the sequence [5, 6, 8, 8, 10, 12, 17, 7, 3, 20, -20] (11 elements), the middle is 12.
    Let's test a clear even case: [1, 2, 3, 4]. Middle should be 2 or 3 depending on definition.
    For N=4, indices 0, 1, 2, 3. Middle element is often index floor((N-1)/2) or ceil((N-1)/2).
    The provided doctest sequence has 11 elements, middle index is 5 (value 12).
    Let's test a list of 4 elements: [1, 2, 3, 4]. Slow starts at 1, Fast starts at 1.
    1. fast=3, slow=2
    2. fast=None (stops). slow=3. Returns 3. (If N=4, indices 0,1,2,3. Middle is 2 or 3).
    Let's rely on the logic derived from the doctest sequence which implies the slow pointer lands on 12.
    """
    link = LinkedList()
    link.push(1)
    link.push(2)
    link.push(3)
    link.push(4)
    # For [1, 2, 3, 4]:
    # Start: S=1, F=1
    # Iter 1: F moves to 3, S moves to 2
    # Iter 2: F moves to None (3.next.next is None), S moves to 3. Loop terminates. Returns 3.
    result = link.middle_element()
    assert result == 3

def test_middle_element_odd_number_of_elements():
    """
    This test verifies the behavior for an odd number of elements, ensuring the slow/fast pointer logic correctly finds the exact middle element.
    Based on the doctest, an odd length list (11 elements) returns the 6th element (index 5, value 12).
    """
    link = LinkedList()
    data = [5, 6, 8, 8, 10, 12, 17, 7, 3, 20, -20]
    for item in data:
        link.push(item)
    
    # Expected result based on doctest: 12
    result = link.middle_element()
    assert result == 12

def test_middle_element_with_negative_numbers():
    """
    This test ensures the middle element calculation works correctly when negative numbers are involved, as seen in the doctest.
    """
    link = LinkedList()
    link.push(-10)
    link.push(0)
    link.push(10)
    result = link.middle_element()
    # For [-10, 0, 10]:
    # Start: S=-10, F=-10
    # Iter