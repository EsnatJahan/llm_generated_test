import pytest
from source_module import Node, make_linked_list

def test_node_initialization_with_data():
    """Tests if the Node constructor correctly initializes data and next to None."""
    node = Node(data=42)
    assert node.data == 42
    assert node.next is None

def test_node_initialization_with_none_data():
    """Tests if the Node constructor correctly initializes data to None."""
    node = Node()
    assert node.data is None
    assert node.next is None

def test_node_repr_single_node():
    """Tests the __repr__ method for a single-node list."""
    node = Node(100)
    expected_repr = "<100> ---> <END>"
    assert repr(node) == expected_repr

def test_node_repr_multiple_nodes():
    """Tests the __repr__ method for a multi-node list."""
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node1.next = node2
    node2.next = node3

    expected_repr = "<1> ---> <2> ---> <3> ---> <END>"
    assert repr(node1) == expected_repr

def test_make_linked_list_empty_list():
    """Tests that make_linked_list raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="The Elements List is empty"):
        make_linked_list([])

def test_make_linked_list_empty_tuple():
    """Tests that make_linked_list raises ValueError for an empty tuple."""
    with pytest.raises(ValueError, match="The Elements List is empty"):
        make_linked_list(())

def test_make_linked_list_single_element_list():
    """Tests make_linked_list with a single element in a list."""
    elements = [1]
    head = make_linked_list(elements)
    
    # Check head data
    assert head.data == 1
    assert head.next is None
    
    # Check representation based on doctest
    assert repr(head) == "<1> ---> <END>"

def test_make_linked_list_single_element_tuple():
    """Tests make_linked_list with a single element in a tuple."""
    elements = (5,)
    head = make_linked_list(elements)
    
    # Check head data
    assert head.data == 5
    assert head.next is None
    
    # Check representation based on doctest
    assert repr(head) == "<5> ---> <END>"

def test_make_linked_list_multiple_elements_list():
    """Tests make_linked_list with a standard list of multiple elements."""
    elements = [1, 3, 5, 32, 44, 12, 43]
    head = make_linked_list(elements)
    
    # Check head
    assert head.data == 1
    
    # Check structure and representation based on doctest
    expected_repr = "<1> ---> <3> ---> <5> ---> <32> ---> <44> ---> <12> ---> <43> ---> <END>"
    assert repr(head) == expected_repr
    
    # Verify chain integrity (optional but good practice)
    current = head
    assert current.next.data == 3
    assert current.next.next.data == 5
    assert current.next.next.next.data == 32
    assert current.next.next.next.next.data == 44
    assert current.next.next.next.next.next.data == 12
    assert current.next.next.next.next.next.next.data == 43
    assert current.next.next.next.next.next.next.next is None

def test_make_linked_list_multiple_elements_tuple():
    """Tests make_linked_list with a standard tuple of multiple elements."""
    elements = (1, 3, 5, 32, 44, 12, 43)
    head = make_linked_list(elements)
    
    # Check head
    assert head.data == 1
    
    # Check structure and representation based on doctest