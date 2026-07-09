import pytest
from source_module import HashTable, ResizableHashTable

class TestHashTable:
    """Tests for the HashTable class."""

    def test_initialization_default_size(self):
        """Test initialization with default size (11)."""
        ht = HashTable()
        assert ht.size == 11
        assert ht._len == 0
        assert len(ht._keys) == 11
        assert all(k is HashTable._empty for k in ht._keys)
        assert all(v is HashTable._empty for v in ht._values)

    def test_initialization_custom_size(self):
        """Test initialization with a custom size."""
        ht = HashTable(size=5)
        assert ht.size == 5
        assert ht._len == 0
        assert len(ht._keys) == 5

    def test_hash_function(self):
        """Test the hash function for different keys."""
        ht = HashTable(size=11)
        assert ht.hash(10) == 10 % 11  # 10
        assert ht.hash(11) == 11 % 11  # 0
        assert ht.hash(22) == 22 % 11  # 0
        assert ht.hash(1) == 1 % 11    # 1
        assert ht.hash(-1) == -1 % 11  # 10 (Python's % handles negative numbers correctly for positive divisor)

    def test_rehash_function(self):
        """Test the _rehash function for linear probing."""
        ht = HashTable(size=11)
        # Test rehash from index 0
        assert ht._rehash(0) == 1
        # Test rehash from index 10 (last index)
        assert ht._rehash(10) == 0

    def test_put_and_get_basic(self):
        """Test putting and getting a new key-value pair."""
        ht = HashTable(size=11)
        ht.put(1, "value1")
        assert ht._len == 1
        assert ht.get(1) == "value1"
        assert ht.get(99) is None

    def test_put_and_get_collision_and_probing(self):
        """Test putting keys that cause collisions and checking retrieval via probing."""
        ht = HashTable(size=5) # Small size to force collisions easily
        # Hash(1) = 1 % 5 = 1
        ht.put(1, "v1")
        # Hash(6) = 6 % 5 = 1 (Collision with 1)
        ht.put(6, "v6")
        assert ht._len == 2
        assert ht.get(1) == "v1"
        assert ht.get(6) == "v6"

        # Test retrieval after probing (assuming linear probing works)
        # If 6 hashes to 1, it should be at index 1.
        # If 1 hashes to 1, it should be at index 1.
        # The implementation uses hash() = key % size.
        # For key=6, hash=1. If index 1 is occupied by key=1, it probes to index 2.
        # Let's trace:
        # put(1, "v1"): hash=1. _keys[1]=1, _values[1]="v1". _len=1.
        # put(6, "v6"): hash=1. _keys[1] is 1 (not empty/deleted). Probes. hash_ becomes (1+1)%5 = 2.
        # _keys[2] is empty. _keys[2]=6, _values[2]="v6". _len=2.
        assert ht.get(6) == "v6"

    def test_put_update_existing_key(self):
        """Test updating the value for an existing key."""
        ht = HashTable(size=11)
        ht.put(5, "old_value")
        assert ht._len == 1
        
        ht.put(5, "new_value")
        assert ht._len == 1 # Length should not change
        assert ht.get(5) == "new_value"