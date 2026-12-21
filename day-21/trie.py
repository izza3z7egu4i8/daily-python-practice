"""Day 21: Trie (prefix tree) with insert, search and prefix check."""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _walk(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "banana", "band"]:
        trie.insert(word)

    assert trie.search("apple")
    assert trie.search("app")
    assert not trie.search("appl")
    assert not trie.search("ban")
    assert trie.starts_with("ban")
    assert trie.starts_with("ap")
    assert not trie.starts_with("cat")
    print("All tests passed.")
