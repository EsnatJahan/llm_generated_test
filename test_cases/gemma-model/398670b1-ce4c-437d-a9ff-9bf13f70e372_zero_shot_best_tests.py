import pytest
from source_module import Union, num_islands

class TestUnion:
    """Tests for the Union-Find (Union) class."""

    def test_initialization(self):
        """Test that the Union object initializes correctly."""
        u = Union()
        assert u.parents == {}
        assert u.size == {}
        assert u.count == 0

    def test_add_element(self):
        """Test adding a single element to the set."""
        u = Union()
        u.add(1)
        assert u.parents == {1: 1}
        assert u.size == {1: 1}
        assert u.count == 1

        u.add(2)
        assert u.parents == {1: 1, 2: 2}
        assert u.size == {1: 1, 2: 1}
        assert u.count == 2

    def test_root_of_single_element(self):
        """Test finding the root of an element that is its own parent."""
        u = Union()
        u.add(5)
        assert u.root(5) == 5

    def test_root_after_unite(self):
        """Test finding the root after elements have been united."""
        u = Union()
        u.add(1)
        u.add(2)
        u.add(3)
        u.unite(1, 2)  # Assume 2 becomes root of 1's set (or vice versa based on size)
        
        # Check if root(1) == root(2)
        root1 = u.root(1)
        root2 = u.root(2)
        assert root1 == root2
        
        # Check if root(3) is different from root(1)
        root3 = u.root(3)
        assert root1 != root3

    def test_unite_no_change_when_already_united(self):
        """Test uniting two elements already in the same set."""
        u = Union()
        u.add(1)
        u.add(2)
        u.unite(1, 2)
        
        # Check initial state after unite(1, 2)
        initial_count = u.count
        
        # Unite again
        u.unite(1, 2)
        
        # Count should not decrease if roots are the same
        assert u.count == initial_count

    def test_unite_merging_sets(self):
        """Test merging two distinct sets and updating size/count."""
        u = Union()
        u.add(1)
        u.add(2)
        u.add(3)
        u.add(4)

        # Initial state: count=4, sizes={1:1, 2:1, 3:1, 4:1}
        
        # Unite 1 and 2. Assume root(1) becomes root(2) (or vice versa)
        u.unite(1, 2)
        # After unite(1, 2), one set of size 1 merges into another of size 1.
        # Let's trace: If size[root1] > size[root2] is false (1==1), root1=1, root2=2 (arbitrary choice if sizes are equal)
        # parents[1] = 2, size[2] = 2, count = 3
        assert u.count == 3
        assert u.size == {1: 1, 2: 2, 3: 1, 4: 1} # Size of root 1 is now 1, size of root 2 is now 2

        # Unite 3 and 4.
        u.unite(3, 4)
        # root(3) and root(4) are different. Sizes are equal (1==1).
        # Let's assume root(3) becomes root(4).
        # parents[3] = 4, size[4] = 2, count = 2
        assert u.count == 2
        assert u.size == {1: 1, 2: 2, 3: 1, 4: 2} # Size of root 4 is now 2

        # Unite root(1) (which is 2) and root(3) (