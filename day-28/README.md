# Day 28: Huffman coding

Build a Huffman tree from character frequencies with a min-heap:
repeatedly merge the two lowest-frequency nodes until one tree remains.
Walking the tree (left = `0`, right = `1`) gives each symbol a prefix
code, so frequent symbols get shorter codes and the bit stream can be
decoded unambiguously.

Run it:

```bash
python3 day-28/huffman_coding.py
```

The script encodes a sample sentence, asserts the decode round-trip is
lossless, checks the prefix property and edge cases (empty text, single
repeated symbol), and prints the codes and the bit savings.
