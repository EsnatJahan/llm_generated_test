import pytest
from source_module import Node, swap_pairs

@pytest.fixture
def list_1_2_3_4():
    """Fixture to create a linked list: 1 -> 2 -> 3 -> 4"""
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    return head

@pytest.fixture
def empty_list():
    """Fixture to create an empty linked list (None head)"""
    return None

def test_swap_pairs_normal_case(list_1_2_3_4):
    """Test swapping pairs in a list of length 4: 1->2->3->4 becomes 2->1->4->3"""
    head = list_1_2_3_4
    result_head = swap_pairs(head)

    # Check the new head
    assert result_head.val == 2
    assert result_head.next.val == 1

    # Check the rest of the list
    assert result_head.next.next.val == 4
    assert result_head.next.next.next.val == 3
    assert result_head.next.next.next.next is None

def test_swap_pairs_empty_list():
    """Test swapping pairs on an empty list (None head) should return None"""
    head = None
    result_head = swap_pairs(head)
    assert result_head is None

def test_swap_pairs_single_node():
    """Test swapping pairs on a single node list (1) should return the same list"""
    head = Node(1)
    result_head = swap_pairs(head)

    # The implementation uses a dummy node, so the returned head points to the original head
    assert result_head.val == 1
    assert result_head.next is None

def test_swap_pairs_two_nodes():
    """Test swapping pairs on a two-node list (1->2) should return 2->1"""
    head = Node(1)
    head.next = Node(2)
    result_head = swap_pairs(head)

    # The implementation uses a dummy node, so the returned head points to the swapped start
    assert result_head.val == 2
    assert result_head.next.val == 1
    assert result_head.next.next is None

def test_swap_pairs_odd_length_list():
    """Test swapping pairs on a list of odd length (1->2->3) should result in 2->1->3"""
    head = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    head.next = node2
    node2.next = node3
    
    result_head = swap_pairs(head)

    # Expected: 2 -> 1 -> 3
    assert result_head.val == 2
    assert result_head.next.val == 1
    assert result_head.next.next.val == 3
    assert result_head.next.next.next is None

def test_swap_pairs_longer_even_list():
    """Test swapping pairs on a longer even list (1->2->3->4->5->6) should result in 2->1->4->3->6->5"""
    n1 = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n4 = Node(4)
    n5 = Node(5)
    n6 = Node(6)

    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n5
    n5.next = n6

    result_head = swap_pairs(n1)

    # Expected: 2 -> 1 -> 4 -> 3 -> 6 -> 5
    assert result_head.val == 2
    assert result_head.next.val == 1
    assert result_head.next.next.val == 4
    assert result_head.next.next.next.val == 3
    assert result_head.next.next.next.next.val == 6
    assert result_head.next.next.next.next.next.val == 5
    assert result_head