import pytest
from source_module import Node, make_linked_list

def test_node_initialization_with_data():
    """Tests if a Node is initialized correctly with data."""
    node = Node(10)
    assert node.data == 10
    assert node.next is None

def test_node_initialization_with_none_data():
    """Tests if a Node is initialized correctly with None data."""
    node = Node(None)
    assert node.data is None
    assert node.next is None

def test_node_repr_single_node():
    """Tests the __repr__ method for a single-node list."""
    node = Node(42)
    expected_repr = "<42> ---> <END>"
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
    
    # Based on doctest: make_linked_list([1]) -> <1> ---> <END>
    expected_repr = "<1> ---> <END>"
    assert repr(head) == expected_repr
    assert head.data == 1
    assert head.next is None

def test_make_linked_list_single_element_tuple():
    """Tests make_linked_list with a single element in a tuple."""
    elements = (1,)
    head = make_linked_list(elements)
    
    # Based on doctest: make_linked_list((1,)) -> <1> ---> <END>
    expected_repr = "<1> ---> <END>"
    assert repr(head) == expected_repr
    assert head.data == 1
    assert head.next is None

def test_make_linked_list_complex_list():
    """Tests make_linked_list with a complex list of integers."""
    elements = [1, 3, 5, 32, 44, 12, 43]
    head = make_linked_list(elements)
    
    # Based on doctest: make_linked_list([1, 3, 5, 32, 44, 12, 43])
    expected_repr = "<1> ---> <3> ---> <5> ---> <32> ---> <44> ---> <12> ---> <43> ---> <END>"
    assert repr(head) == expected_repr
    assert head.data == 1
    
    # Verify structure manually
    current = head
    assert current.next.data == 3
    assert current.next.next.data == 5
    assert current.next.next.next.data == 32
    assert current.next.next.next.next.data == 44
    assert current.next.next.next.next.next.data == 12
    assert current.next.next.next.next.next.next.data == 43
    assert current.next.next.next.next.next.next.next is None