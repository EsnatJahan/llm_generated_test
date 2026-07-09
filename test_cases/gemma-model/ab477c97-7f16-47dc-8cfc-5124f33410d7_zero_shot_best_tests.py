from queue import Queue
from collections.abc import Sequence
import pytest
import operator
from source_module import SegmentTreeNode, SegmentTree

class TestSegmentTreeNode:
    """Tests for the SegmentTreeNode class."""

    def test_segment_tree_node_initialization(self):
        """Tests if SegmentTreeNode initializes correctly with start, end, val, and calculated mid."""
        node = SegmentTreeNode(start=1, end=4, val=10)
        assert node.start == 1
        assert node.end == 4
        assert node.val == 10
        assert node.mid == (1 + 4) // 2  # mid should be 2
        assert node.left is None
        assert node.right is None

        node_with_children = SegmentTreeNode(start=0, end=3, val=100, left=SegmentTreeNode(0, 1, 50), right=SegmentTreeNode(2, 3, 75))
        assert node_with_children.start == 0
        assert node_with_children.end == 3
        assert node_with_children.val == 125  # 50 + 75
        assert node_with_children.mid == 1

    def test_segment_tree_node_repr(self):
        """Tests the __repr__ method of SegmentTreeNode."""
        node = SegmentTreeNode(0, 0, 5)
        assert repr(node) == "SegmentTreeNode(start=0, end=0, val=5)"

class TestSegmentTree:
    """Tests for the SegmentTree class."""

    def test_initialization_and_build_add(self):
        """Tests initialization with an array and operator.add function, verifying the initial tree structure."""
        collection = [2, 1, 5, 3, 4]
        st = SegmentTree(collection, operator.add)

        # Check root value (2+1+5+3+4 = 15)
        assert st.root.val == 15
        assert st.root.start == 0
        assert st.root.end == 4

        # Check leaf nodes
        assert st.root.left.val == 3  # 2 + 1
        assert st.root.right.val == 7  # 5 + 3

        # Check structure integrity (based on doctest traversal)
        expected_nodes = [
            SegmentTreeNode(start=0, end=4, val=15),
            SegmentTreeNode(start=0, end=2, val=8),
            SegmentTreeNode(start=3, end=4, val=7),
            SegmentTreeNode(start=0, end=1, val=3),
            SegmentTreeNode(start=2, end=2, val=5),
            SegmentTreeNode(start=3, end=3, val=3),
            SegmentTreeNode(start=4, end=4, val=4),
            SegmentTreeNode(start=0, end=0, val=2),
            SegmentTreeNode(start=1, end=1, val=1)
        ]
        assert tuple(st.traverse()) == tuple(expected_nodes)

    def test_initialization_and_build_max(self):
        """Tests initialization with an array and operator.max function."""
        collection = [2, 1, 5, 3, 4]
        st = SegmentTree(collection, max)

        # Check root value (max of [2, 1, 5, 3, 4] = 5)
        assert st.root.val == 5

        # Check structure integrity (based on doctest traversal for max)
        expected_nodes = [
            SegmentTreeNode(start=0, end=4, val=5),
            SegmentTreeNode(start=0, end=2, val=5),
            SegmentTreeNode(start=3, end=4, val=4),
            SegmentTreeNode(start=0, end=1, val=2),
            SegmentTreeNode(start=2, end=2, val=5),
            SegmentTreeNode(start=3, end=3, val=3),
            SegmentTreeNode(start=4, end=4, val=4),
            SegmentTreeNode(start=0, end=0, val=2),
            SegmentTreeNode(start=1, end=1, val=1)
        ]
        assert tuple(st.traverse()) == tuple(expected_nodes)

# --- New tests from Iteration 2 ---
from queue import Queue
from collections.abc import Sequence
import pytest
from unittest.mock import patch
from source_module import SegmentTree, SegmentTreeNode

# Helper function to check the structure of the tree traversal for verification
def get_traverse_values(tree):
    """Helper to extract values from a SegmentTree traversal."""
    values = []
    for node in tree.traverse():
        values.append((node.start, node.end, node.val))
    return values

class TestSegmentTreeNode:
    """Tests for the SegmentTreeNode class."""

    def test_segment_tree_node_initialization(self):
        """Test initialization of SegmentTreeNode with children."""
        node = SegmentTreeNode(start=1, end=3, val=10, left=SegmentTreeNode(start=1, end=2, val=5), right=SegmentTreeNode(start=3, end=3, val=3))
        assert node.start == 1
        assert node.end == 3
        assert node.val == 10
        assert node.mid == 2
        assert node.left is not None
        assert node.right is not None
        assert node.left.start == 1 and node.left.end == 2
        assert node.right.start == 3 and node.right.end == 3

    def test_segment_tree_node_repr(self):
        """Test the __repr__ method of SegmentTreeNode."""
        node = SegmentTreeNode(start=0, end=4, val=15)
        assert repr(node) == "SegmentTreeNode(start=0, end=4, val=15)"

class TestSegmentTree:
    """Tests for the SegmentTree class."""

    @pytest.fixture
    def add_tree(self):
        """Fixture for SegmentTree initialized with operator.add."""
        import operator
        return SegmentTree([2, 1, 5, 3, 4], operator.add)

    @pytest.fixture
    def max_tree(self):
        """Fixture for SegmentTree initialized with max function."""
        import operator
        return SegmentTree([2, 1, 5, 3, 4], max)

    @pytest.fixture
    def min_tree(self):
        """Fixture for SegmentTree initialized with min function."""
        import operator
        return SegmentTree([2, 1, 5, 3, 4], min)

    def test_initialization_and_build_add(self, add_tree):
        """Test initialization and traversal for addition operation."""
        # Based on doctest: initial sum of [2, 1, 5, 3, 4] is 15
        tree = add_tree
        
        # Check root value (sum of all elements)
        assert tree.root.val == 15
        
        # Check traversal structure and values (derived from doctest)
        expected_traverse = [
            SegmentTreeNode(start=0, end=4, val=15),
            SegmentTreeNode(start=0, end=2, val=8),
            SegmentTreeNode(start=3, end=4, val=7),
            SegmentTreeNode(start=0, end=1, val=3),
            SegmentTreeNode(start=2, end=2, val=5),
            SegmentTreeNode(start=3, end=3, val=3),
            SegmentTreeNode(start=4, end=4, val=4),
            SegmentTreeNode(start=0, end=0, val=2),
            SegmentTreeNode(start=1, end=1, val=1)
        ]
        assert get_traverse_values(tree) == expected_traverse

    def test_update_and_query_add(self, add_tree):
        """Test update operation followed by range query for addition."""
        # Based on doctest: update(1, 5) on [2, 1, 5, 3, 4] -> [2, 6, 5, 3, 4]. Query(1, 3) = 6+5+3 = 14? Wait, doctest says 13.
        # Original array: [2, 1, 5, 3, 4]. Indices 0, 1, 2, 3, 4.
        # Update index 1 (value 1) to 5. New array: [2, 5, 5, 3, 4].
        # Query(1, 3) -> 5 + 5 +