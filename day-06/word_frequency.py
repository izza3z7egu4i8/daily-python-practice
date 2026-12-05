"""Day 6: word frequency counter.

Count how often each word appears in a text, ignoring case and
punctuation, and return the words ranked by frequency.
"""

import re
from collections import Counter


def word_frequency(text):
    """Return a list of (word, count) pairs, most frequent first."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts = Counter(words)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


def top_n(text, n=3):
    """Return the n most frequent words as (word, count) pairs."""
    return word_frequency(text)[:n]


if __name__ == "__main__":
    sample = "The cat sat on the mat. The cat slept, and the dog barked."
    for word, count in word_frequency(sample):
        print(f"{word}: {count}")
    print("Top 3:", top_n(sample, 3))


def _self_test():
    assert word_frequency("The cat sat. The cat slept.") == [
        ("cat", 2), ("the", 2), ("sat", 1), ("slept", 1),
    ]
    # Punctuation and mixed case do not create separate entries.
    assert word_frequency("Hello, HELLO! hello?") == [("hello", 3)]
    assert word_frequency("") == []
    assert top_n("a b a c a b", 2) == [("a", 3), ("b", 2)]


_self_test()
