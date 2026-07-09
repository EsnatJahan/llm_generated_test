import pytest
from source_module import Union, num_islands

class TestUnion:
    """Tests for the Union-Find data structure class."""

    def test_union_initialization(self):
        """Tests that the Union object initializes correctly."""
        u = Union()
        assert u.parents == {}
        assert u.size == {}
        assert u.count == 0

    def test_add_element(self):
        """Tests adding a single element to the set."""
        u = Union()
        u.add(1)
        assert u.parents == {1: 1}
        assert u.size == {1: 1}
        assert u.count == 1

        u.add(2)
        assert u.parents == {1: 1, 2: 2}
        assert u.size == {1: 1, 2: 1}
        assert u.count == 2

    def test_root_initial_element(self):
        """Tests finding the root of a newly added element."""
        u = Union()
        u.add(5)
        assert u.root(5) == 5

    def test_root_after_unite(self):
        """Tests finding the root after elements have been united."""
        u = Union()
        u.add(1)
        u.add(2)
        u.unite(1, 2)
        
        root1 = u.root(1)
        root2 = u.root(2)
        
        assert root1 == root2
        # Check if the root is the representative (which depends on size comparison in unite)
        # Since size[1] (or root1) will be <= size[2] (or root2) after unite, root2 should be the final root if size[root1] <= size[root2]
        # In this case, size[1]=1, size[2]=1. If size[root1] > size[root2] is false, root1 becomes root2.
        assert u.parents[root1] == root2 # root1 was merged into root2

    def test_unite_same_set(self):
        """Tests uniting two elements already in the same set (should do nothing)."""
        u = Union()
        u.add(1)
        u.add(2)
        u.unite(1, 2)
        
        initial_count = u.count
        u.unite(1, 2)
        
        assert u.count == initial_count
        assert u.root(1) == u.root(2)

    def test_unite_merging(self):
        """Tests merging two distinct sets and updating size and count."""
        u = Union()
        u.add(1)
        u.add(2)
        u.add(3)
        u.add(4)
        
        # Initial state: count=4, sizes={1:1, 2:1, 3:1, 4:1}
        
        # Unite 1 and 3. Assume root1=1, root2=3. If size[1] <= size[3], 1 merges into 3.
        u.unite(1, 3)
        
        # Check state after uniting 1 and 3
        root_of_1_3 = u.root(1)
        assert u.root(3) == root_of_1_3
        assert u.count == 3
        
        # Check sizes: The new root (say R) should have size 2 (1+1)
        # We need to find the actual root to check its size, but we can check the parent structure.
        # Since unite prioritizes the smaller root becoming the child of the larger root, 
        # we check the size of the resulting root.
        
        # If 1 merged into 3 (i.e., root1=1, root2=3, and size[1] <= size[3]):
        # parents[1] = 3, size[3] = 2
        
        # We check the size of the representative element (which might be 3 or 1 depending on implementation details, but size is tracked at the root)
        final_root = u.root(1)
        assert u.size[final_root] == 2
        assert u.count == 3