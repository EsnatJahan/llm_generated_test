import unittest
import pytest
from source_module import Node, intersection

@pytest.fixture
def list_1():
    """Fixture for the first linked list: 1 -> 3 -> 5 -> 7 -> 9 -> 11"""
    h1 = Node(1)
    h1.next = Node(3)
    h1.next.next = Node(5)
    h1.next.next.next = Node(7)
    h1.next.next.next.next = Node(9)
    h1.next.next.next.next.next = Node(11)
    return h1

@pytest.fixture
def list_2_intersecting():
    """Fixture for the second linked list that intersects list_1 at node 7: 7 -> 9 -> 11"""
    h2 = Node(7)
    h2.next = Node(9)
    h2.next.next = Node(11)
    return h2

@pytest.fixture
def list_2_no_intersect():
    """Fixture for a second list with no intersection: 2 -> 4 -> 6"""
    h2 = Node(2)
    h2.next = Node(4)
    h2.next.next = Node(6)
    return h2

@pytest.fixture
def list_2_empty():
    """Fixture for an empty list"""
    return None

def test_intersection_standard_case(list_1, list_2_intersecting):
    """Test intersection when a common node exists (Node 7)."""
    # list_1: 1 -> 3 -> 5 -> 7 -> 9 -> 11
    # list_2: 7 -> 9 -> 11
    # Expected intersection node value is 7
    result_node = intersection(list_1, list_2_intersecting)
    assert result_node is not None
    assert result_node.val == 7

def test_intersection_no_intersection(list_1, list_2_no_intersect):
    """Test intersection when no common nodes exist."""
    # list_1: 1 -> 3 -> 5 -> 7 -> 9 -> 11
    # list_2: 2 -> 4 -> 6
    result_node = intersection(list_1, list_2_no_intersect)
    assert result_node is None

def test_intersection_one_list_empty(list_1, list_2_empty):
    """Test intersection when the second list is empty."""
    # list_1: 1 -> 3 -> 5 -> 7 -> 9 -> 11
    # list_2: None
    result_node = intersection(list_1, list_2_empty)
    assert result_node is None

def test_intersection_other_list_empty(list_2_empty, list_1):
    """Test intersection when the first list is empty."""
    # list_1: None
    # list_2: 2 -> 4 -> 6
    result_node = intersection(list_2_empty, list_1)
    assert result_node is None

def test_intersection_identical_lists(list_1):
    """Test intersection when both lists are identical."""
    # list_1: 1 -> 3 -> 5 -> 7 -> 9 -> 11
    result_node = intersection(list_1, list_1)
    assert result_node is not None
    # The first common node encountered during traversal should be returned.
    # Since they are identical, the first node (1) should be the first match if traversal starts from the head.
    # However, the logic seems designed to find the *first* node where the paths merge or where the shorter list catches up.
    # Given the structure, the first node of list_1 (1) will be compared against list_1 (1).
    # Let's trace:
    # count=1. h1=3, h2=3.
    # ... eventually, when h1=7 and h2=7, it should return 7.
    # Since list_1 is 1->3->5->7->9->11, and list_1 is the second argument, the logic should find the first node present in both.
    # Since they are identical, the first node (1) is present.
    # Let's rely on the logic finding the first node that exists in