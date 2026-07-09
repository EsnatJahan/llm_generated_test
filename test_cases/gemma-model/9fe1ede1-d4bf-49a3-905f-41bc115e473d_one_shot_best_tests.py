import pytest
from source_module import HashTable, ResizableHashTable

class TestHashTable:
    """Tests for the HashTable class."""

    def test_initialization_default_size(self):
        """Test initialization with default size (11)."""
        ht = HashTable()
        assert ht.size == 11
        assert ht._len == 0
        assert len(ht) == 0

    def test_initialization_custom_size(self):
        """Test initialization with a custom size."""
        ht = HashTable(size=5)
        assert ht.size == 5
        assert ht._len == 0
        assert len(ht) == 0

    def test_hash_function(self):
        """Test the hash function for various keys."""
        ht = HashTable(size=11)
        assert ht.hash(1) == 1 % 11
        assert ht.hash(11) == 0 % 11
        assert ht.hash(12) == 1 % 11
        assert ht.hash(-1) == 10 % 11
        assert ht.hash(0) == 0 % 11

    def test_put_and_get_basic(self):
        """Test basic put and get operations."""
        ht = HashTable(size=11)
        ht.put("a", 100)
        assert ht.get("a") == 100
        assert len(ht) == 1

    def test_put_update_existing_key(self):
        """Test updating a value for an existing key."""
        ht = HashTable(size=11)
        ht.put("a", 100)
        ht.put("a", 200)
        assert ht.get("a") == 200
        assert len(ht) == 1

    def test_get_non_existent_key(self):
        """Test getting a key that has not been inserted."""
        ht = HashTable(size=11)
        assert ht.get("b") is None

    def test_del_basic(self):
        """Test deleting an existing key."""
        ht = HashTable(size=11)
        ht.put("a", 100)
        ht.del_("a")
        assert ht.get("a") is None
        assert len(ht) == 0

    def test_del_non_existent_key(self):
        """Test deleting a key that does not exist."""
        ht = HashTable(size=11)
        # Should return None as per implementation logic for non-existent key deletion
        assert ht.del_("b") is None
        assert len(ht) == 0

    def test_len_after_operations(self):
        """Test the length property after multiple puts and deletes."""
        ht = HashTable(size=11)
        ht.put(1, 'v1')
        ht.put(2, 'v2')
        assert len(ht) == 2
        ht.del_(1)
        assert len(ht) == 1
        ht.put(3, 'v3')
        assert len(ht) == 2

    def test_getitem_and_setitem(self):
        """Test __getitem__ and __setitem__ functionality."""
        ht = HashTable(size=11)
        ht["key1"] = "value1"
        assert ht["key1"] == "value1"
        ht["key2"] = 42
        assert ht["key2"] == 42
        assert len(ht) == 2

    def test_delitem(self):
        """Test __delitem__ functionality."""
        ht = HashTable(size=11)
        ht["k1"] = 1
        assert ht["k1"] == 1
        del ht["k1"]
        assert ht.get("k1") is None
        assert len(ht) == 0

    def test_rehash_behavior_simple(self):
        """Test the _rehash function behavior (linear probing)."""
        ht = HashTable(size=5)
        # Initial hash for 0 is 0 % 5 = 0
        # Initial hash for 1 is 1 % 5 = 1
        # If we put key 0, it lands at index 0.
        ht.put(0, "val0")