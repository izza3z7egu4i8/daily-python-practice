"""Day 28: Huffman coding.

Build a Huffman tree from character frequencies, derive prefix codes,
and encode/decode a short string.
"""

import heapq
from collections import Counter
from itertools import count


class Node:
    __slots__ = ("freq", "symbol", "left", "right")

    def __init__(self, freq, symbol=None, left=None, right=None):
        self.freq = freq
        self.symbol = symbol
        self.left = left
        self.right = right


def build_codes(text):
    """Return {symbol: bit-string} Huffman codes for text."""
    freqs = Counter(text)
    if not freqs:
        return {}
    if len(freqs) == 1:
        return {next(iter(freqs)): "0"}

    tie = count()
    heap = [(freq, next(tie), Node(freq, symbol)) for symbol, freq in freqs.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        parent = Node(f1 + f2, left=left, right=right)
        heapq.heappush(heap, (parent.freq, next(tie), parent))

    codes = {}

    def walk(node, prefix):
        if node.symbol is not None:
            codes[node.symbol] = prefix
            return
        walk(node.left, prefix + "0")
        walk(node.right, prefix + "1")

    walk(heap[0][2], "")
    return codes


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, codes):
    reverse = {code: symbol for symbol, code in codes.items()}
    out, cur = [], ""
    for bit in bits:
        cur += bit
        if cur in reverse:
            out.append(reverse[cur])
            cur = ""
    if cur:
        raise ValueError("incomplete bit sequence")
    return "".join(out)


if __name__ == "__main__":
    text = "huffman coding gives frequent symbols shorter codes"
    codes = build_codes(text)
    bits = encode(text, codes)

    # Round-trip must be lossless.
    assert decode(bits, codes) == text
    # Prefix property: no code is a prefix of another.
    values = list(codes.values())
    for a in values:
        for b in values:
            if a is not b:
                assert not b.startswith(a)
    # Edge cases.
    assert build_codes("") == {}
    assert decode(encode("aaa", build_codes("aaa")), build_codes("aaa")) == "aaa"
    # Compression actually helps on skewed text.
    skewed = "a" * 100 + "b" * 10 + "c"
    assert len(encode(skewed, build_codes(skewed))) < len(skewed) * 2

    print("codes:", dict(sorted(codes.items())))
    print(f"{len(text)} chars -> {len(bits)} bits (vs {len(text) * 8} bits at 8 bits/char)")
    print("all tests passed")
