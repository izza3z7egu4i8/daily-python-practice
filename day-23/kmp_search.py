"""Day 23: KMP string matching.

Build the LPS (longest proper prefix which is also suffix) table for the
pattern, then scan the text once without ever moving the text index back.
Overall O(n + m) time.
"""


def build_lps(pattern: str) -> list[int]:
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp_search(text: str, pattern: str) -> list[int]:
    """Return all starting indices where pattern occurs in text."""
    if not pattern:
        return list(range(len(text) + 1))
    if len(pattern) > len(text):
        return []

    lps = build_lps(pattern)
    matches: list[int] = []
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                matches.append(i - j)
                j = lps[j - 1]
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return matches


if __name__ == "__main__":
    assert build_lps("ababaca") == [0, 0, 1, 2, 3, 0, 1]
    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert kmp_search("aaaaa", "aaa") == [0, 1, 2]
    assert kmp_search("hello", "xyz") == []
    assert kmp_search("abc", "abcd") == []
    assert kmp_search("abc", "") == [0, 1, 2, 3]
    print("all tests passed")
