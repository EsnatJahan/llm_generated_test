import pytest
from source_module import Node, swap_pairs

@pytest.fixture
def list_one_to_four():
    """Fixture to create a linked list: 1 -> 2 -> 3 -> 4"""
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    return head

@pytest.fixture
def list_one_to_one():
    """Fixture to create a linked list: 1"""
    return Node(1)

@pytest.fixture
def list_empty():
    """Fixture to create an empty linked list (None head)"""
    return None

def test_swap_pairs_normal_case(list_one_to_four):
    """Test swapping pairs in a list of even length (1->2->3->4 becomes 2->1->4->3)."""
    head = list_one_to_four
    result_head = swap_pairs(head)

    # Expected result: 2 -> 1 -> 4 -> 3
    assert result_head.val == 2
    assert result_head.next.val == 1
    assert result_head.next.next.val == 4
    assert result_head.next.next.next.val == 3
    assert result_head.next.next.next.next is None

def test_swap_pairs_empty_list():
    """Test swapping pairs on an empty list (None)."""
    head = None
    result_head = swap_pairs(head)
    assert result_head is None

def test_swap_pairs_single_node():
    """Test swapping pairs on a list with a single node (1)."""
    head = Node(1)
    result_head = swap_pairs(head)
    # Should return the original head
    assert result_head.val == 1
    assert result_head.next is None

def test_swap_pairs_even_length_two_nodes():
    """Test swapping pairs on a list of exactly two nodes (1->2 becomes 2->1)."""
    head = Node(1)
    head.next = Node(2)
    result_head = swap_pairs(head)

    # Expected result: 2 -> 1
    assert result_head.val == 2
    assert result_head.next.val == 1
    assert result_head.next.next is None

def test_swap_pairs_odd_length_three_nodes():
    """Test swapping pairs in a list of odd length (1->2->3 becomes 2->1->3)."""
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    result_head = swap_pairs(head)

    # Expected result: 2 -> 1 -> 3
    assert result_head.val == 2
    assert result_head.next.val == 1
    assert result_head.next.next.val == 3
    assert result_head.next.next.next is None

def test_swap_pairs_longer_even_list():
    """Test swapping pairs in a longer even list (1->2->3->4->5->6 becomes 2->1->4->3->6->5)."""
    head = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n4 = Node(4)
    n5 = Node(5)
    n6 = Node(6)

    head.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n5
    n5.next = n6

    result_head = swap_pairs(head)

    # Expected result: 2 -> 1 -> 4 -> 3 -> 6 -> 5
    assert result_head.val == 2
    assert result_head.next.val == 1
    assert result_head.next.next.val == 4
    assert result_head.next.next.next.val == 3
    assert result_head.next.next.next.next.val == 6
    assert result_head.next.next.next.next.next.val == 5