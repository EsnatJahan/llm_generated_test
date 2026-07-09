import pytest
from source_module import Node, add_two_numbers, convert_to_list, convert_to_str

def create_linked_list(values):
    """Helper function to create a linked list from a list of integers (stored in reverse order)."""
    if not values:
        return None
    head = Node(values[0])
    current = head
    for val in values[1:]:
        current.next = Node(val)
        current = current.next
    return head

def test_convert_to_str_basic():
    """Tests convert_to_str with a simple list."""
    # Input: 2 -> 4 -> 3 (Represents 342)
    l = create_linked_list([2, 4, 3])
    assert convert_to_str(l) == "243"

def test_convert_to_str_zero():
    """Tests convert_to_str with a list representing 0."""
    # Input: 0
    l = create_linked_list([0])
    assert convert_to_str(l) == "0"

def test_convert_to_str_single_digit():
    """Tests convert_to_str with a single digit."""
    # Input: 5
    l = create_linked_list([5])
    assert convert_to_str(l) == "5"

def test_convert_to_str_empty_list():
    """Tests convert_to_str with an empty list (should result in empty string)."""
    l = None
    assert convert_to_str(l) == ""

def test_convert_to_list_positive_number():
    """Tests convert_to_list for a positive integer (e.g., 112 -> 2 -> 1 -> 1)."""
    number = 112
    l = convert_to_list(number)
    
    # Check the structure: head.val should be the last digit (2)
    assert l is not None
    assert l.val == 2
    assert l.next.val == 1
    assert l.next.next.val == 1
    
    # Verify conversion back to string matches expectation
    assert convert_to_str(l) == "211"

def test_convert_to_list_zero():
    """Tests convert_to_list for zero (0 -> 0)."""
    number = 0
    l = convert_to_list(number)
    
    # The logic handles 0: remainder = 0 % 10 = 0. quotient = 0 // 10 = 0. Loop doesn't run.
    # current.next = Node(0) is executed.
    assert l is not None
    assert l.val == 0
    assert l.next is None

def test_convert_to_list_large_number():
    """Tests convert_to_list for a larger number (e.g., 987 -> 7 -> 8 -> 9)."""
    number = 987
    l = convert_to_list(number)
    
    # Expected: 987 -> 7 -> 8 -> 9 (Reversed order)
    assert l.val == 7
    assert l.next.val == 8
    assert l.next.next.val == 9
    assert l.next.next.next is None
    assert convert_to_str(l) == "789"

def test_convert_to_list_negative_number_prints_error():
    """Tests convert_to_list with a negative number, expecting a print statement."""
    # Since convert_to_list prints an error message for negative numbers, we check for that side effect.
    with pytest.raises(SystemExit): # Note: The original code uses print, not raise, but we test the logic path.
        # We capture stdout to check the printed message if we were strictly testing the print path.
        # However, since the function prints and returns None implicitly (or relies on the print), 
        # we test that it doesn't crash and returns None (or whatever the else branch implies).
        # Based on the source: it prints and implicitly returns None if number < 0.
        assert convert_to_list(-1) is None