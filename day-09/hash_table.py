"""Day 9: simple hash table with separate chaining.

A small hash table built on a list of buckets. Each bucket holds a list of
(key, value) pairs, so collisions are resolved by chaining. Keys must be
hashable; the table grows (rehashes) when the load factor exceeds 0.75.
"""


class HashTable:
    """A minimal dict-like hash table."""

    def __init__(self, capacity=8):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        return hash(key) % len(self._buckets)

    def __len__(self):
        return self._size

    def __contains__(self, key):
        bucket = self._buckets[self._index(key)]
        return any(k == key for k, _ in bucket)

    def put(self, key, value):
        """Insert or overwrite the value for key."""
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > 0.75:
            self._rehash()

    def get(self, key, default=None):
        """Return the value for key, or default when the key is absent."""
        bucket = self._buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return default

    def delete(self, key):
        """Remove key; return True when the key existed, else False."""
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def _rehash(self):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(len(old_buckets) * 2)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)


if __name__ == "__main__":
    table = HashTable()
    assert len(table) == 0
    assert table.get("missing") is None
    assert "missing" not in table

    # Basic put / get / overwrite.
    table.put("apple", 3)
    table.put("banana", 5)
    assert table.get("apple") == 3
    assert table.get("banana") == 5
    assert "apple" in table
    assert len(table) == 2
    table.put("apple", 10)
    assert table.get("apple") == 10
    assert len(table) == 2

    # Delete and absent keys.
    assert table.delete("banana") is True
    assert table.get("banana") is None
    assert "banana" not in table
    assert table.delete("banana") is False
    assert len(table) == 1

    # Collisions and growth: force many keys through a tiny table.
    small = HashTable(capacity=4)
    for i in range(50):
        small.put(f"key-{i}", i * 2)
    assert len(small) == 50
    for i in range(50):
        assert small.get(f"key-{i}") == i * 2
    assert len(small._buckets) >= 8  # rehashed at least once

    print("All hash table checks passed.")
