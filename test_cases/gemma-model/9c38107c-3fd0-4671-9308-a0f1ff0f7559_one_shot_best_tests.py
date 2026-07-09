import unittest
import pytest
from source_module import Node, intersection

def create_list_1():
    """Helper to create the first linked list: 1 -> 3 -> 5 -> 7 -> 9 -> 11"""
    n1 = Node(1)
    n3 = Node(3)
    n5 = Node(5)
    n7 = Node(7)
    n9 = Node(9)
    n11 = Node(11)
    n1.next = n3
    n3.next = n5
    n5.next = n7
    n7.next = n9
    n9.next = n11
    return n1

def create_list_2_intersecting():
    """Helper to create the second linked list: 2 -> 4 -> 6 -> 7 -> 9 -> 11"""
    n2 = Node(2)
    n4 = Node(4)
    n6 = Node(6)
    n7 = Node(7)
    n9 = Node(9)
    n11 = Node(11)
    n2.next = n4
    n4.next = n6
    n6.next = n7
    n7.next = n9
    n9.next = n11
    return n2

def create_list_2_no_intersect():
    """Helper to create a second list with no intersection: 8 -> 10 -> 12"""
    n8 = Node(8)
    n10 = Node(10)
    n12 = Node(12)
    n8.next = n10
    n10.next = n12
    return n8

def create_list_2_partial_intersect():
    """Helper to create a second list that partially intersects: 1 -> 3 -> 5"""
    n1 = Node(1)
    n3 = Node(3)
    n5 = Node(5)
    n1.next = n3
    n3.next = n5
    return n1

def test_node_initialization():
    """Test the __init__ method of the Node class."""
    node = Node(100)
    assert node.val == 100
    assert node.next is None

    node_none = Node()
    assert node_none.val is None
    assert node_none.next is None

def test_intersection_full_overlap():
    """Test intersection when lists have a significant overlap (e.g., 7, 9, 11)."""
    h1 = create_list_1()  # 1 -> 3 -> 5 -> 7 -> 9 -> 11
    h2 = create_list_2_intersecting() # 2 -> 4 -> 6 -> 7 -> 9 -> 11
    
    # The expected intersection node is the first match encountered during the merge phase.
    # Based on the provided example structure, the intersection logic seems designed to find *a* common node.
    # The example in the source code implies the result should be the Node object itself, 
    # but the test asserts against .val.
    result_node = intersection(h1, h2)
    assert result_node is not None
    assert result_node.val == 7

def test_intersection_no_overlap():
    """Test intersection when the lists have no common nodes."""
    h1 = create_list_1()  # 1, 3, 5, 7, 9, 11
    h2 = create_list_2_no_intersect() # 8, 10, 12
    
    result = intersection(h1, h2)
    assert result is None

def test_intersection_one_list_is_empty():
    """Test intersection when one list is empty (h2 is None)."""
    h1 = create_list_1()
    h2 = None
    
    # The loop condition `while h1 or h2:` handles this. If h2 is None, it proceeds with h1.
    # The logic relies on flag setting when one list ends.
    result = intersection(h1, h2)
    assert result is None

def test_intersection_one_list_is_single_node_match():
    """Test intersection where one list is a prefix of the other, and the end node matches."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import Node, intersection

# FIX: The previous test failed with AttributeError: 'NoneType' on line 29.
# This likely happened when one list was empty, leading to issues when accessing
# .next on None or when flag handling was incorrect for empty lists.
# I will write specific tests for empty lists and edge cases.

def test_intersection_no_overlap_empty_lists():
    """Test case where both lists are empty."""
    # FIX: Test case for two empty lists. Expected result is None.
    h1 = None
    h2 = None
    assert intersection(h1, h2) is None

def test_intersection_one_list_empty():
    """Test case where the first list is empty."""
    # FIX: Test case where one list is empty. Expected result is None.
    h1 = None
    h2 = Node(1)
    assert intersection(h1, h2) is None

def test_intersection_one_list_is_single_node_match():
    """Test case where one list has a single node that is not in the other."""
    # This test is kept for coverage, ensuring single node logic is robust.
    h1 = Node(1)
    h2 = Node(2)
    assert intersection(h1, h2) is None

def test_intersection_one_list_is_single_node_match_found():
    """Test case where a single node exists in the other list."""
    # This test is kept for coverage, ensuring single node match logic is robust.
    h1 = Node(1)
    h2 = Node(1)
    assert intersection(h1, h2) is h1

def test_intersection_full_overlap_example():
    """Test case replicating the example from the docstring (1->3->5, 7->9->11, 2->4->6)."""
    # FIX: Replicating the complex example from the docstring to ensure core logic works.
    # List 1: 1 -> 3 -> 5 -> 7 -> 9 -> 11
    # List 2: 2 -> 4 -> 6 -> 7 -> 9 -> 11
    # Expected intersection node is 7.
    a1 = Node(1)
    b1 = Node(3)
    c1 = Node(5)
    d = Node(7)
    e = Node(9)
    f = Node(11)

    a1.next = b1
    b1.next = c1
    c1.next = d
    d.next = e
    e.next = f

    a2 = Node(2)
    b2 = Node(4)
    c2 = Node(6)
    d2 = Node(7)
    e2 = Node(9)
    f2 = Node(11)

    a2.next = b2
    b2.next = c2
    c2.next = d2
    d2.next = e2
    e2.next = f2

    # The intersection should be the node object 'd' (value 7) or 'd2' (value 7)
    # Since the function returns the node object itself, we check its value.
    result_node = intersection(a1, a2)
    assert result_node is not None
    assert result_node.val == 7

def test_intersection_no_overlap_different_lists():
    """Test case where lists have no common nodes."""
    # FIX: Test case for lists with no intersection.
    h1 = Node(1)
    h1.next = Node(2)
    h2 = Node(3)
    h2.next = Node(4)
    assert intersection(h1, h2) is None

def test_intersection_one_list_is_longer():
    """Test case where one list is significantly longer than the other."""
    # FIX: Test case focusing on the logic where one list is much longer,
    # ensuring the 'catch up' mechanism works correctly.
    # List 1 (Shorter): 1 -> 2
    # List 2 (Longer): 1 -> 3 -> 4 -> 5 -> 6
    h1 = Node(1)
    h1.next = Node(2)

    h2 = Node(1)
    h2.next = Node