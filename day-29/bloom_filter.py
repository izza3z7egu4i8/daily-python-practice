"""Day 29: Bloom filter.

A Bloom filter answers set-membership queries with a bit array and
several hash functions. Adding an item sets k bits; querying checks
those k bits. If any is 0 the item is definitely absent; if all are 1
it is probably present (false positives possible, false negatives not).
"""

import hashlib
import math


class BloomFilter:
    def __init__(self, expected_items: int, false_positive_rate: float = 0.01):
        if expected_items <= 0:
            raise ValueError("expected_items must be positive")
        if not 0 < false_positive_rate < 1:
            raise ValueError("false_positive_rate must be in (0, 1)")
        # Optimal bit-array size m and hash count k for the target rate.
        self.size = math.ceil(
            -expected_items * math.log(false_positive_rate) / (math.log(2) ** 2)
        )
        self.hash_count = max(1, round(self.size / expected_items * math.log(2)))
        self.bits = bytearray((self.size + 7) // 8)
        self.count = 0

    def _positions(self, item: str):
        digest = hashlib.sha256(item.encode("utf-8")).digest()
        h1 = int.from_bytes(digest[:8], "big")
        h2 = int.from_bytes(digest[8:16], "big") or 1
        # Double hashing: k positions from two base hashes.
        for i in range(self.hash_count):
            yield (h1 + i * h2) % self.size

    def add(self, item: str) -> None:
        for pos in self._positions(item):
            self.bits[pos // 8] |= 1 << (pos % 8)
        self.count += 1

    def __contains__(self, item: str) -> bool:
        return all(
            self.bits[pos // 8] >> (pos % 8) & 1 for pos in self._positions(item)
        )


def main() -> None:
    words = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
    bloom = BloomFilter(expected_items=100, false_positive_rate=0.01)
    for word in words:
        bloom.add(word)

    # No false negatives: everything added must be found.
    for word in words:
        assert word in bloom, word

    # Most absent words should be reported absent.
    absent = [f"missing-{i}" for i in range(1000)]
    false_positives = sum(1 for word in absent if word in bloom)
    assert false_positives < 50, false_positives  # well under 5% here

    # Empty filter contains nothing.
    assert "apple" not in BloomFilter(10)

    print(f"bits={bloom.size} hashes={bloom.hash_count} items={bloom.count}")
    print(f"false positives: {false_positives}/1000 absent words")
    print("all tests passed")


if __name__ == "__main__":
    main()
