"""Day 24: edit distance (Levenshtein distance).

Compute the minimum number of single-character insertions, deletions,
or substitutions needed to turn one string into another, using
dynamic programming with two rows to save memory.
"""


def edit_distance(a: str, b: str) -> int:
    """Return the Levenshtein distance between strings a and b."""
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)

    # previous[j] = distance between a[:i-1] and b[:j]
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        current = [i]
        for j, cb in enumerate(b, start=1):
            substitution = previous[j - 1] + (0 if ca == cb else 1)
            deletion = previous[j] + 1
            insertion = current[j - 1] + 1
            current.append(min(substitution, deletion, insertion))
        previous = current
    return previous[-1]


if __name__ == "__main__":
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("horse", "ros") == 3
    assert edit_distance("intention", "execution") == 5
    print("All tests passed.")
    print("edit_distance('kitten', 'sitting') =", edit_distance("kitten", "sitting"))
