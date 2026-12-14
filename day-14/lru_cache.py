"""Day 14: LRU cache with OrderedDict.

get/put are O(1): OrderedDict keeps insertion order, move_to_end marks
recent use, and popitem(last=False) evicts the least recently used entry.
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._data: OrderedDict = OrderedDict()

    def get(self, key, default=None):
        if key not in self._data:
            return default
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key, value) -> None:
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)

    def __len__(self) -> int:
        return len(self._data)

    def __contains__(self, key) -> bool:
        return key in self._data


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1          # a is now most recently used
    cache.put("c", 3)                   # evicts b, the least recently used
    assert "b" not in cache
    assert cache.get("c") == 3
    assert cache.get("missing") is None
    cache.put("a", 10)                  # update refreshes recency
    cache.put("d", 4)                   # evicts c
    assert "c" not in cache and cache.get("a") == 10
    assert len(cache) == 2
    print("All tests passed")
